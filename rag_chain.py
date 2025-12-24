from langchain_ollama import OllamaLLM
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import PromptTemplate

DB_PATH = "vector_db"

# 1️⃣ Embeddings (low RAM, free)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 2️⃣ Vector database
vector_db = Chroma(
    persist_directory=DB_PATH,
    embedding_function=embeddings
)

# 3️⃣ Retriever
retriever = vector_db.as_retriever(search_kwargs={"k": 4})

# 4️⃣ Prompt template
prompt = PromptTemplate(
    template="""
You are an academic assistant.
Answer ONLY using the provided context.
If the answer is not present, say:
"I don't know based on the course material."

Context:
{context}

Question:
{question}

Answer:
""",
    input_variables=["context", "question"]
)

# 5️⃣ Local LLM (free)
llm = OllamaLLM(
    model="mistral",
    temperature=0.1
)

# 6️⃣ Ask function
def ask(question: str):
    # Retrieve documents (new API)
    docs = retriever.invoke(question)

    if not docs:
        return "I don't know based on the course material.", []

    # Build context
    context = "\n\n".join(doc.page_content for doc in docs)

    # Format prompt
    full_prompt = prompt.format(
        context=context,
        question=question
    )

    # Generate answer
    answer = llm.invoke(full_prompt)

    # Collect sources
    sources = {
        doc.metadata.get("source", "unknown")
        for doc in docs
    }

    return answer, sources
