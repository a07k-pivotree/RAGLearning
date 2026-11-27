# embed.py - turn every chunk in chunks.json into an embedding vector.
import json
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv()  # reads GEMINI_API_KEY from .env

MODEL = "gemini-embedding-2"  # fallback: "gemini-embedding-001"

client = genai.Client()
chunks = json.loads(Path("chunks.json").read_text(encoding="utf-8"))


def format_doc(text):
    # gemini-embedding-2 expects this structure for documents
    return f"title: none | text: {text}"


for i, chunk in enumerate(chunks, 1):
    result = client.models.embed_content(
        model=MODEL,
        contents=format_doc(chunk["text"]),
    )
    chunk["embedding"] = result.embeddings[0].values
    print(f"embedded {i}/{len(chunks)}  ({chunk['id']})")
    time.sleep(0.3)  # stay under rate limits

Path("embeddings.json").write_text(json.dumps(chunks), encoding="utf-8")

print(f"\nDone. Vector length: {len(chunks[0]['embedding'])}")
print("First 5 numbers of chunk 0:", chunks[0]["embedding"][:5])
