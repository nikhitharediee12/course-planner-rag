from src.planner import generate_answer

test_queries = [
    "Can I take Database Management if I completed CSE 310?",
    "Can I take Database Management without CSE 310?",
    "I completed CSE 225, can I take Computer Organization?",
    "Can I take Computer Organization without CSE 225?",
    "I completed CSE 240, CSE 310 and CSE 225, can I take Programming Languages?",
    "I completed CSE 240 and CSE 310, can I take Programming Languages?",
    "Can I take Software Engineering if I completed CSE 360 and ECE 400?",
    "Can I take Software Engineering without CSE 360?",
    "Can I take Machine Learning if I completed CSE 240 and CSE 310?",
    "Can I take Machine Learning with only CSE 310?",

    "What do I need before taking Database Management?",
    "What courses are required before Programming Languages?",
    "What should I complete before Software Engineering?",
    "What prerequisites are needed for Machine Learning?",
    "What is the prerequisite chain for advanced CSE courses?",

    "Are prerequisites mandatory?",
    "Do I need to complete prerequisites before advanced courses?",
    "What are the academic rules for course enrollment?",
    "Can I skip prerequisites with special approval?",
    "What are the program requirements for the degree?",

    "Who teaches CSE 412?",
    "Is CSE 310 difficult?",
    "Which semester is CSE 412 offered?",
    "Is this course easy?",
    "Which professor is best for CSE 330?"
]

print("\n📊 Running Evaluation...\n")

for i, query in enumerate(test_queries, 1):
    result = generate_answer(query)

    print("=" * 60)
    print(f"Q{i}: {query}")
    print("Answer:", result["answer"])
    print("Why:", result["why"])
    print("Citations:", result["citations"])

print("\n✅ Evaluation Complete!\n")