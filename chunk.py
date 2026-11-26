# chunk.py
import json
import os
from pathlib import Path

# Default 350; set CHUNK_WORDS env var to try other sizes without editing the file
CHUNK_WORDS = int(os.environ.get("CHUNK_WORDS", 350))  # 350 words is roughly 450-500 tokens
OVERLAP_WORDS = 40   # shared words between neighbouring chunks


def load_doc(path):
    text = path.read_text(encoding="utf-8")
    first_line, _, body = text.partition("\n")
    source = first_line.replace("SOURCE:", "").strip()
    return source, body.strip()


def chunk_words(text, size, overlap):
    words = text.split()
    step = size - overlap
    chunks = []
    for start in range(0, len(words), step):
        piece = words[start:start + size]
        if len(piece) < 50 and chunks:   # skip a tiny leftover tail
            break
        chunks.append(" ".join(piece))
    return chunks


all_chunks = []
for path in sorted(Path("data").glob("*.md")):
    source, body = load_doc(path)
    for i, text in enumerate(chunk_words(body, CHUNK_WORDS, OVERLAP_WORDS)):
        all_chunks.append({
            "id": f"{path.stem}_{i:03d}",
            "source": source,
            "chunk_index": i,
            "text": text,
        })

Path("chunks.json").write_text(
    json.dumps(all_chunks, indent=2, ensure_ascii=False), encoding="utf-8"
)

print(f"Chunk size: {CHUNK_WORDS} words")
print(f"Documents: {len(list(Path('data').glob('*.md')))}")
print(f"Chunks:    {len(all_chunks)}")
for c in all_chunks[:3]:
    print("\n---", c["id"], "|", c["source"])
    print(c["text"][:300], "...")
