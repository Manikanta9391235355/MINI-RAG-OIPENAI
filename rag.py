import json
import math
from dotenv import load_dotenv
from openai import OpenAI

# ✅ Load environment variables
load_dotenv()

# ✅ Create OpenAI client (key now loaded)
client = OpenAI()

def cosine_similarity(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x*x for x in a))
    norm_b = math.sqrt(sum(x*x for x in b))
    return dot / (norm_a * norm_b)

def retrieve(query, top_k=3):
    with open("vectors.json") as f:
        vectors = json.load(f)

    query_embedding = client.embeddings.create(
        model="text-embedding-3-small",
        input=query
    ).data[0].embedding

    scored = []
    for v in vectors:
        score = cosine_similarity(query_embedding, v["embedding"])
        scored.append((score, v))

    scored.sort(reverse=True, key=lambda x: x[0])
    return scored[:top_k]

def generate_answer(query):
    docs = retrieve(query)

    context = ""
    for i, (_, d) in enumerate(docs):
        context += f"[{i+1}] {d['text']}\n"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Answer only from the context. Use citations."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{query}"}
        ]
    )

    return response.choices[0].message.content, docs
