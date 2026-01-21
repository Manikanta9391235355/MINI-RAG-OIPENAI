# 🩺 Healthcare RAG Application

This is a **Healthcare Retrieval-Augmented Generation (RAG) project** built using **OpenAI** and **LangChain**.  
The system allows users to ask healthcare-related questions and get **accurate answers** by retrieving relevant context from a **large healthcare dataset**.

---

LIVE LINK:https://mini-rag-oipenai-cjh4yzm8gnk6xrzkcfnexi.streamlit.app/

## ⚡ Features

- Uses **OpenAI embeddings** (`text-embedding-3-small`) to convert healthcare text into vectors.
- Stores vectors in **ChromaDB** for semantic search.
- Splits large text into manageable chunks using **CharacterTextSplitter**.
- Answers user queries with **GPT models** (`gpt-4o-mini`) using **RAG approach**.
- Web-based **interactive UI** using **Streamlit**.
- Works with **one large healthcare text file** as a source.
- Beginner-friendly, free to run with only an **OpenAI API key**.

---


---

## ⚙ Setup Instructions (Beginner-Friendly)

### 1. Clone the repository

```bash

pip install -r requirements.txt
