import json
import math
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

# Read text
with open("data/sample.txt", encoding="utf-8") as f:
    text = f.read()

# Simple chunking
def chunk_text(text, size=800, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start += size - overlap
    return chunks

chunks = chunk_text(text)

vectors = []

for i, chunk in enumerate(chunks):
    embedding = client.embeddings.create(
        model="text-embedding-3-small",
        input=chunk
    ).data[0].embedding

    vectors.append({
        "id": i,
        "text": chunk,
        "embedding": embedding
    })

with open("vectors.json", "w") as f:
    json.dump(vectors, f)

print("✅ Ingestion complete")
