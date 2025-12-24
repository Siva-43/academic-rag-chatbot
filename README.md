# 📘 Course & Exam RAG Chatbot (Local + Free)

A fully local Retrieval-Augmented Generation (RAG) chatbot that answers questions **only from course notes and past exam papers**, with citation support.

This project is designed for:
- Academic use
- Resume / internship projects
- Research / thesis work
- Low-RAM laptops
- 100% free & offline inference

---

## 🚀 Features

- 📄 PDF ingestion (course notes + exams)
- 🔍 Semantic search using ChromaDB
- 🧠 Local LLM inference using Ollama (Mistral)
- 📌 Source citations for every answer
- 🛑 Anti-hallucination prompt (answers only from PDFs)
- 💻 Runs fully offline after setup

---

## 🧱 Tech Stack

| Component | Tool |
|---------|------|
| LLM | Mistral (via Ollama) |
| Embeddings | all-MiniLM-L6-v2 |
| Vector DB | Chroma (local) |
| Framework | LangChain (Runnable API) |
| UI | Streamlit |

---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Install Ollama

Download from:
👉 https://ollama.com

Then pull model:

ollama pull mistral

4️⃣ Add PDFs

Place course notes and exam PDFs inside:

data/

5️⃣ Index Documents
python ingest.py

6️⃣ Run the App
streamlit run app.py


Open browser:

http://localhost:8501

🧪 Example Question
Explain supervised learning


Answer:
Generated from course notes

Sources:

ml_course_notes.pdf

ml_past_exam.pdf

🛡️ Anti-Hallucination Policy

If an answer is not found in the provided documents, the system responds:

"I don't know based on the course material."

📚 Academic Use

This project can be extended for:

Thesis / dissertation

University knowledge assistants

Internal document QA systems
