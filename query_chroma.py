# query_chroma.py - the Day 4 similarity check, rebuilt on Chroma.
import chromadb
from dotenv import load_dotenv
from google import genai

load_dotenv()
MODEL = "gemini-embedding-2"
client = genai.Client()
collection = chromadb.PersistentClient(path="chroma_db").get_collection("oms_docs")


def search(question, k=3):
    q = client.models.embed_content(
        model=MODEL,
        contents=f"task: search result | query: {question}",
    ).embeddings[0].values
    res = collection.query(query_embeddings=[q], n_results=k)
    print("\nQ:", question)
    for i in range(k):
        similarity = 1 - res["distances"][0][i]   # cosine distance -> similarity
        print(f"  {similarity:.3f}  {res['ids'][0][i]}  {res['metadatas'][0][i]['source']}")


if __name__ == "__main__":
    for question in [
        "What is an orchestration event?",
        "How does a workflow run a ruleset?",
        "How do I name a workflow?",
        "How do I bake a cake?",
    ]:
        search(question)
