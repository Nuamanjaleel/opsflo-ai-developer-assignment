"""Streamlit web demo for both tasks (published version of the CLI apps).

Run locally:  streamlit run app.py
The app reuses the exact same modules as the command-line versions.
"""
import sys
from pathlib import Path

# Streamlit Cloud ships an old sqlite3; ChromaDB needs >= 3.35. Swap in pysqlite3 if installed.
try:
    __import__("pysqlite3")
    sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")
except ImportError:
    pass

import os

import streamlit as st

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "task-1-maintenance-agent"))
sys.path.insert(0, str(ROOT / "task-4-rag-assistant"))

# On Streamlit Cloud the key comes from st.secrets; locally from .env
try:
    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass  # no secrets file locally: the .env file is used instead

st.set_page_config(page_title="OpsFlo AI Assignment", page_icon="🛠️", layout="wide")
st.title("OpsFlo AI Developer Assignment")
st.caption("Task 1: Intelligent Maintenance Agent · Task 4: Maintenance RAG Assistant · by Nuaman M")

if not os.getenv("GROQ_API_KEY"):
    from dotenv import find_dotenv, load_dotenv
    load_dotenv(find_dotenv())
if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY is not set. Add it in Streamlit Cloud under Settings > Secrets, or in a local .env file.")

tab1, tab4 = st.tabs(["Task 1 · Maintenance Agent", "Task 4 · RAG Assistant"])

# ---------------- Task 1 ----------------
with tab1:
    from classifier import classify_complaint
    from database import fetch_all, init_db, save_result

    init_db()
    st.subheader("Classify a maintenance complaint")
    examples = (ROOT / "task-1-maintenance-agent" / "sample_inputs" / "complaints.txt").read_text(encoding="utf-8").splitlines()
    pick = st.selectbox("Try an example or write your own below", ["(write my own)"] + [e for e in examples if e.strip()])
    text = st.text_area("Complaint", value="" if pick == "(write my own)" else pick, height=90)
    if st.button("Classify and store", type="primary", disabled=not text.strip()):
        with st.spinner("Asking the LLM..."):
            result = classify_complaint(text.strip())
            row_id = save_result(result)
        c1, c2 = st.columns(2)
        c1.metric("Category", result.category)
        c2.metric("Priority", result.priority)
        st.write("**Reason:**", result.reason)
        st.json({"id": row_id, **result.model_dump()})
        st.success(f"Stored in SQLite as row {row_id}")
    with st.expander("Stored complaints (SQLite table)"):
        st.dataframe(fetch_all(), use_container_width=True)

# ---------------- Task 4 ----------------
with tab4:
    from chunking import chunk_documents
    from document_loader import load_documents
    from llm_handler import answer
    from retriever import retrieve
    from vector_store import build_index

    @st.cache_resource(show_spinner="Building the vector index (first load only)...")
    def index_once():
        docs = load_documents()
        chunks = chunk_documents(docs)
        return len(docs), build_index(chunks)

    n_docs, n_chunks = index_once()
    st.subheader("Ask the maintenance knowledge base")
    st.caption(f"{n_docs} documents · {n_chunks} chunks · all-MiniLM-L6-v2 embeddings · ChromaDB")
    qs = (ROOT / "task-4-rag-assistant" / "sample_questions.txt").read_text(encoding="utf-8").splitlines()
    pick_q = st.selectbox("Try an example or write your own below", ["(write my own)"] + [q for q in qs if q.strip()])
    question = st.text_input("Question", value="" if pick_q == "(write my own)" else pick_q)
    if st.button("Ask", type="primary", disabled=not question.strip()):
        with st.spinner("Retrieving and answering..."):
            chunks = retrieve(question.strip(), k=3)
            reply = answer(question.strip(), chunks)
        st.markdown("### Answer")
        st.write(reply)
        st.markdown("### Retrieved chunks")
        if not chunks:
            st.info("No chunk passed the relevance threshold, so the LLM was not called.")
        for i, c in enumerate(chunks, 1):
            with st.expander(f"{i}. {c['source']}  ·  distance {c['distance']}"):
                st.text(c["text"])
