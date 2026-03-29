import streamlit as st
from src.planner import generate_answer

# Page config
st.set_page_config(page_title="AI Course Planner", layout="centered")

# Custom CSS (🔥 makes it look clean)
st.markdown("""
    <style>
        .main-title {
            font-size: 32px;
            font-weight: 600;
            margin-bottom: 10px;
        }
        .section-title {
            font-size: 20px;
            font-weight: 600;
            margin-top: 25px;
            margin-bottom: 10px;
        }
        .answer-box {
            background-color: #f6f8fa;
            padding: 12px;
            border-radius: 8px;
            border: 1px solid #ddd;
        }
        .small-text {
            color: #555;
            font-size: 14px;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="main-title">AI Course Planner</div>', unsafe_allow_html=True)
st.markdown('<div class="small-text">Retrieval-Augmented system for course eligibility and planning</div>', unsafe_allow_html=True)
st.divider()
# Input
query = st.text_input("Enter your question")

if st.button("Get Answer"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Processing..."):
            result = generate_answer(query)

        # Answer
        st.markdown('<div class="section-title">Answer</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="answer-box">{result["answer"]}</div>', unsafe_allow_html=True)

        # Why
        if result["why"]:
            st.markdown('<div class="section-title">Why</div>', unsafe_allow_html=True)
            for w in result["why"]:
                st.write(f"- {w}")

        # Citations
        if result["citations"]:
            st.markdown('<div class="section-title">Citations</div>', unsafe_allow_html=True)
            for c in result["citations"]:
                st.write(f"- {c}")

        # Clarifications
        if result["clarifications"]:
            st.markdown('<div class="section-title">Clarifying Questions</div>', unsafe_allow_html=True)
            for q in result["clarifications"]:
                st.write(f"- {q}")

        # Not in catalog
        if result["not_in_catalog"]:
            st.markdown('<div class="section-title">Not in Catalog</div>', unsafe_allow_html=True)
            for n in result["not_in_catalog"]:
                st.write(f"- {n}")
        if "verification" in result and not result["verification"]["verified"]:
            st.error("⚠️ Verification Issues Detected:")
            for issue in result["verification"]["issues"]:
                st.write(f"- {issue}")