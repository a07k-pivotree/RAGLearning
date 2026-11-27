# check_similarity.py - sanity check: do similar meanings land close together?
import json
from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-embedding-2"
client = genai.Client()
chunks = json.loads(Path("embeddings.json").read_text(encoding="utf-8"))
matrix = np.array([c["embedding"] for c in chunks])
matrix = matrix / np.linalg.norm(matrix, axis=1, keepdims=True)


def top_matches(question, k=3):
    q = client.models.embed_content(
        model=MODEL,
        contents=f"task: search result | query: {question}",
    ).embeddings[0].values
    q = np.array(q)
    q = q / np.linalg.norm(q)
    scores = matrix @ q
    for idx in np.argsort(scores)[::-1][:k]:
        print(f"  {scores[idx]:.3f}  {chunks[idx]['id']}  {chunks[idx]['source']}")


if __name__ == "__main__":
    for question in [
        "What is an orchestration event?",
        "How does a workflow run a ruleset?",
        "How do I bake a cake?",
    ]:
        print("\nQ:", question)
        top_matches(question)
