from src.retriever import load_retriever
import re


# -------------------------
# Intake Agent
# -------------------------
def intake_agent(query):
    query_clean = query.strip()

    if not query_clean:
        return {
            "valid": False,
            "message": "Please provide a clear question about courses or planning.",
            "completed_courses": [],
            "clarifications": ["What would you like to know about course planning?"]
        }

    query_upper = query.upper()

    all_courses = re.findall(r"CSE\s*\d+|EEE\s*\d+", query_upper)
    without_courses = re.findall(r"WITHOUT\s+(CSE\s*\d+|EEE\s*\d+)", query_upper)

    completed = [c.strip() for c in all_courses if c not in without_courses]

    clarifications = []
    if not completed:
        clarifications.append("Which courses have you already completed?")

    return {
        "valid": True,
        "completed_courses": completed,
        "clarifications": clarifications
    }


# -------------------------
# Retriever Agent (FIXED)
# -------------------------
def retriever_agent(query):
    retriever = load_retriever()

    docs = retriever.invoke(query)

    match = re.search(r"CSE\s*\d+", query.upper())
    if match:
        code = match.group(0)
        extra_docs = retriever.invoke(code)
        docs.extend(extra_docs)

    return docs


# -------------------------
# Extract Prerequisites (FIXED)
# -------------------------
def extract_prerequisites(text):
    lines = text.split("\n")

    for i, line in enumerate(lines):
        if "Prerequisites" in line:

            # Case 1: same line (single-line)
            parts = line.split(":", 1)
            if len(parts) > 1 and parts[1].strip():
                return parts[1].strip()

            # Case 2: next line (multiline)
            for j in range(i + 1, len(lines)):
                next_line = lines[j].strip()

                # Stop if we hit another section
                if any(x in next_line for x in ["Credits", "Source", "Course"]):
                    break

                if next_line:  # first valid line
                    return next_line

    return None


# -------------------------
# Planner Agent (FULL FIX)
# -------------------------
import os
import re

def planner_agent(docs, query):
    query_lower = query.lower()

    # -------------------------
    # Map query → course code
    # -------------------------
    if "programming languages" in query_lower:
        target_code = "CSE 340"
    elif "database" in query_lower:
        target_code = "CSE 412"
    elif "software engineering" in query_lower:
        target_code = "CSE 360"
    elif "computer organization" in query_lower or "architecture" in query_lower:
        target_code = "CSE 330"
    elif "machine learning" in query_lower:
        target_code = "CSE 471"
    else:
        match = re.search(r"CSE\s*\d+", query.upper())
        target_code = match.group(0) if match else None

    if not target_code:
        return None, None, None, None

    # -------------------------
    # STEP 1: Try RAG (normal flow)
    # -------------------------
    for doc in docs:
        text = doc.page_content

        if f"Course: {target_code}" in text:
            prereq = extract_prerequisites(text)

            # ✅ If prerequisites found → return immediately
            if prereq:
                title_match = re.search(r"Course:\s*(.*)", text)
                course = title_match.group(1).strip() if title_match else target_code

                return course, prereq, text, doc.metadata.get("source")

    # -------------------------
    # STEP 2: FALLBACK → direct file read (ONLY if missing)
    # -------------------------
    filename = target_code.lower().replace(" ", "") + ".txt"
    path = os.path.join("data", "raw", filename)

    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()

        prereq = extract_prerequisites(text)

        title_match = re.search(r"Course:\s*(.*)", text)
        course = title_match.group(1).strip() if title_match else target_code

        return course, prereq, text, filename

    # -------------------------
    # FINAL FAIL SAFE
    # -------------------------
    return None, None, None, None


# -------------------------
# Eligibility Logic
# -------------------------
def check_eligibility(completed_courses, prerequisites):
    if not prerequisites:
        return "Need more information"

    missing = []
    parts = prerequisites.split(";")

    for part in parts:
        part = part.strip()

        # 🔥 FIX: normalize CSE/EEE format
        part = part.replace("CSE/EEE", "CSE").replace("EEE", "CSE")

        if " or " in part.lower():
            options = [p.strip() for p in part.split("or")]

            # normalize options too
            options = [opt.replace("CSE/EEE", "CSE").replace("EEE", "CSE") for opt in options]

            if not any(opt in completed_courses for opt in options):
                missing.append(f"one of ({part})")
        else:
            if part not in completed_courses:
                missing.append(part)

    if missing:
        return f"Not eligible (Missing: {', '.join(missing)})"

    return "Eligible"


# -------------------------
# Verifier Agent
# -------------------------
def verifier_agent(answer, prerequisites, completed_courses, source):
    issues = []

    if not source:
        issues.append("Missing citation")

    if prerequisites:
        parts = [p.strip() for p in prerequisites.split(";")]

        missing = []
        for part in parts:
            if " or " in part.lower():
                options = [opt.strip() for opt in part.split("or")]
                if not any(opt in completed_courses for opt in options):
                    missing.append(part)
            else:
                if part not in completed_courses:
                    missing.append(part)

        if "Eligible" in answer and missing:
            issues.append("Wrong eligibility decision")

        if "Not eligible" in answer and not missing:
            issues.append("Wrong eligibility decision")

    return {
        "verified": len(issues) == 0,
        "issues": issues
    }


# -------------------------
# Intent Detection
# -------------------------
def detect_intent(query):
    q = query.lower()

    if "plan" in q or "suggest" in q:
        return "planning"
    elif "can i take" in q:
        return "eligibility"
    else:
        return "general"


# -------------------------
# Main Pipeline
# -------------------------
def generate_answer(query):

    default_verification = {"verified": True, "issues": []}
    intake = intake_agent(query)

    # -------------------------
    # 1. INVALID INPUT
    # -------------------------
    if not intake["valid"]:
        return {
            "answer": intake["message"],
            "why": ["Invalid query"],
            "citations": [],
            "clarifications": intake["clarifications"],
            "not_in_catalog": ["User input insufficient"],
            "verification": default_verification
        }

    # -------------------------
    # 2. GREETING / RANDOM INPUT
    # -------------------------
    if len(query.strip()) < 5 or query.lower() in ["hi", "hello", "hey"]:
        return {
            "answer": "Please ask a clear question about courses or prerequisites.",
            "why": ["Query too vague"],
            "citations": [],
            "clarifications": ["Try asking about course eligibility"],
            "not_in_catalog": ["User input insufficient"],
            "verification": default_verification
        }

    # -------------------------
    # 3. UNSUPPORTED QUESTIONS
    # -------------------------
    if any(word in query.lower() for word in [
        "professor", "semester", "spring", "fall",
        "difficulty", "easy", "hard", "gpa"
    ]):
        return {
            "answer": "I don’t have that information in the provided catalog.",
            "why": ["This type of information is not available in the dataset"],
            "citations": [],
            "clarifications": ["Ask about prerequisites or course planning"],
            "not_in_catalog": ["Requested info not found"],
            "verification": default_verification
        }

    # -------------------------
    # 4. POLICY QUESTIONS (🔥 FIXED)
    # -------------------------
    if any(word in query.lower() for word in [
        "rule", "rules", "policy", "mandatory", "requirement",
        "prerequisite chains", "advanced courses", "enrollment"
    ]):
        try:
            texts = []
            for f in [
                "data/raw/policy.txt",
                "data/raw/program_requirements.txt",
                "data/raw/program_requirements_2.txt"
            ]:
                with open(f, "r", encoding="utf-8") as file:
                    texts.append(file.read())

            return {
                "answer": "Program / Academic policy information",
                "why": [t[:300] for t in texts],
                "citations": ["policy.txt", "program_requirements.txt", "program_requirements_2.txt"],
                "clarifications": ["Do you want help planning courses based on these rules?"],
                "not_in_catalog": [],
                "verification": default_verification
            }
        except:
            pass

    # -------------------------
    # 5. STRICT ELIGIBILITY ONLY
    # -------------------------
    if not any(x in query.lower() for x in ["can i take", "eligible"]):
        return {
            "answer": "I don’t have that information in the provided catalog.",
            "why": ["This query is outside supported scope"],
            "citations": [],
            "clarifications": ["Ask about course eligibility (e.g., 'Can I take CSE 412?')"],
            "not_in_catalog": ["Requested info not found"],
            "verification": default_verification
        }

    # -------------------------
    # 6. NORMAL FLOW
    # -------------------------
    completed = intake["completed_courses"]

    docs = retriever_agent(query)

    course, prerequisites, _, source = planner_agent(docs, query)

    if not course and not prerequisites:
        return {
            "answer": "I don’t have that information in the provided catalog.",
            "why": ["No grounded data"],
            "citations": [],
            "clarifications": ["Check official catalog"],
            "not_in_catalog": ["Requested info not found"],
            "verification": default_verification
        }

    # -------------------------
    # 7. ELIGIBILITY LOGIC
    # -------------------------
    answer = check_eligibility(completed, prerequisites)

    if "Not eligible" in answer:
        why = [f"You are missing required prerequisites: {prerequisites}"]
    else:
        why = [f"You meet all required prerequisites: {prerequisites}"]

    # -------------------------
    # 8. VERIFICATION
    # -------------------------
    verification = verifier_agent(answer, prerequisites, completed, source)

    # -------------------------
    # 9. FINAL OUTPUT
    # -------------------------
    return {
        "answer": answer,
        "why": why,
        "citations": [source] if source else [],
        "clarifications": intake["clarifications"] or ["Do you need help planning further courses?"],
        "not_in_catalog": [
            "Course offering schedule not included",
            "Instructor approvals not included"
        ],
        "verification": verification
    }