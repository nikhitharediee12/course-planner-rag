# 🎓 AI Course Planner (RAG System)

This project is a Retrieval-Augmented Generation (RAG) system designed to assist students with course planning, prerequisite checking, and eligibility decisions.

---

## 🚀 Features

- ✅ Course prerequisite extraction
- ✅ Eligibility checking (Eligible / Not Eligible)
- ✅ Course planning suggestions
- ✅ Academic policy retrieval
- ✅ Safe abstention (no hallucination)
- ✅ Verification layer for correctness
- ✅ Streamlit UI for interaction

---

## 📂 Project Structure
# 🎓 AI Course Planner (RAG System)

This project is a Retrieval-Augmented Generation (RAG) system designed to assist students with course planning, prerequisite checking, and eligibility decisions.

---

## 🚀 Features

- ✅ Course prerequisite extraction
- ✅ Eligibility checking (Eligible / Not Eligible)
- ✅ Course planning suggestions
- ✅ Academic policy retrieval
- ✅ Safe abstention (no hallucination)
- ✅ Verification layer for correctness
- ✅ Streamlit UI for interaction

---

## 📂 Project Structure
# 🎓 AI Course Planner (RAG System)

This project is a Retrieval-Augmented Generation (RAG) system designed to assist students with course planning, prerequisite checking, and eligibility decisions.

---

## 🚀 Features

- ✅ Course prerequisite extraction
- ✅ Eligibility checking (Eligible / Not Eligible)
- ✅ Course planning suggestions
- ✅ Academic policy retrieval
- ✅ Safe abstention (no hallucination)
- ✅ Verification layer for correctness
- ✅ Streamlit UI for interaction

---

## 📂 Project Structure
course-planner-rag/
│
├── data/raw/ # Course + policy documents
├── src/
│ ├── ingestion.py
│ ├── chunking.py
│ ├── vectorstore.py
│ ├── retriever.py
│ └── planner.py
│
├── main.py # Build vector database
├── eval.py # Run evaluation queries
├── app.py # Streamlit UI
└── README.md

---

## ⚙️ Setup Instructions

```bash
git clone <your-repo-link>
cd course-planner-rag

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt


---

Build Vector Database
python main.py

This will:

Load documents
Chunk text
Generate embeddings
Store in FAISS vector database

💬 Run Planner (CLI)
python -m src.planner

Example:

Ask your question: Can I take Database Management if I completed CSE 310?
🌐 Run Web UI
streamlit run app.py

📊 Run Evaluation
python eval.py

This runs 25 test queries:

10 eligibility checks
5 multi-hop reasoning
5 policy/program questions
5 out-of-scope queries

📌 Design

This system follows an agent-based RAG architecture:

Intake Agent → extracts user info
Retriever Agent → fetches relevant documents
Planner Agent → generates decision (eligibility/plan)
Verifier Agent → checks correctness

⚠️ Limitations
Course availability (semester info) not included
Instructor details not included
Based only on provided catalog documents

👨‍💻 Author
Kasala Sai Nikhitha