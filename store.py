# store.py - load embeddings.json into a persistent Chroma collection.
import json
from pathlib import Path

import chromadb

chunks = json.loads(Path("embeddings.json").read_text(encoding="utf-8"))

client = chromadb.PersistentClient(path="chroma_db")

# start fresh each run, so the script is safe to re-run
try:
    client.delete_collection("oms_docs")
except Exception:
    pass

collection = client.create_collection(
    name="oms_docs",
    metadata={"hnsw:space": "cosine"},
)

collection.add(
    ids=[c["id"] for c in chunks],
    embeddings=[c["embedding"] for c in chunks],
    documents=[c["text"] for c in chunks],
    metadatas=[{"source": c["source"], "chunk_index": c["chunk_index"]} for c in chunks],
)

print("Stored chunks:", collection.count())
