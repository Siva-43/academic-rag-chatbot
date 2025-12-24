import streamlit as st
from rag_chain import ask

st.set_page_config(page_title="Course RAG Chatbot")

st.title("📘 Course & Exam RAG Chatbot")

query = st.text_input("Ask a question from your course notes or exams:")

if query:
    answer, sources = ask(query)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Sources")
    for src in sources:
        st.write(f"- {src}")
