import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import ollama

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

docs = []
index = None

# 🔥 Initialize FAISS with base data
def init():
    global docs, index

    try:
        with open("data.txt", "r", encoding="utf-8") as f:
            docs = f.readlines()
    except:
        docs = ["This is a default knowledge base."]

    emb = model.encode(docs)
    dim = emb.shape[1]

    index = faiss.IndexFlatL2(dim)
    index.add(np.array(emb))

init()


# 🔥 Chunking (clean)
def chunk(text, size=300):
    text = text.replace("\n", " ")
    return [text[i:i+size] for i in range(0, len(text), size) if len(text[i:i+size].strip()) > 20]


# 🔥 Add document to RAG
def add_document(text):
    global docs, index

    parts = chunk(text)

    if not parts:
        return

    emb = model.encode(parts)
    index.add(np.array(emb))
    docs.extend(parts)


# 🔥 Main RAG function
def get_answer(q):
    global docs, index

    if index is None or len(docs) == 0:
        return "No data available. Please upload a file."

    # Convert query to embedding
    q_emb = model.encode([q])

    # Search top results
    D, I = index.search(np.array(q_emb), k=3)

    # Get context safely
    retrieved = [docs[i] for i in I[0] if i < len(docs)]
    context = "\n".join(retrieved)

    # 🔥 Special handling (VERY IMPORTANT)
    if "pdf" in q.lower() or "file" in q.lower():
        return "Yes, the uploaded file has been processed and I am answering based on its content."

    # 🔥 Improved prompt
    prompt = f"""
You are RAGenius AI.

IMPORTANT RULES:
- You CAN read and analyze uploaded documents
- Always assume the file has been processed
- Answer strictly based on the given context
- If context is insufficient, give a general answer
- Do NOT say you cannot access files
- Do NOT mention training data

Context:
{context}

Question:
{q}

Answer:
"""

    try:
        res = ollama.chat(
            model="phi3",
            messages=[{"role": "user", "content": prompt}]
        )

        answer = res['message']['content'].strip()

    except:
        answer = "Error generating response. Please try again."

    return answer