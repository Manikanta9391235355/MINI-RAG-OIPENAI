import streamlit as st
from rag import generate_answer
import time

st.title("RAG application for health care")

query = st.text_input("Ask a question")

if query:
    start = time.time()
    answer, docs = generate_answer(query)

    st.markdown("### Answer")
    st.write(answer)

    st.markdown("### Sources")
    for i, d in enumerate(docs):
        st.write(f"[{i+1}]")

    st.write(f"⏱ Time: {time.time() - start:.2f}s")
