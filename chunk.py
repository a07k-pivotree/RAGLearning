# chunk.py
import json
import os
import re
from pathlib import Path

# Default 350; set CHUNK_WORDS env var to try other sizes without editing the file
CHUNK_WORDS = int(os.environ.get("CHUNK_WORDS", 350))  # 350 words is roughly 450-500 tokens
OVERLAP_WORDS = 40   # shared words between neighbouring chunks


CODE_BLOCK = re.compile(r"(```[^\n]*\n)(.*?)(```)", re.S)


def _strip_block_numbers(match):
    """Remove the line-number column from one fenced code block.

    The scraped pages glue the number to the start of each code line (`1{`, `2  "id": ...`,
    or a bare `15` for an empty line). Only strip when the block counts 1, 2, 3, ... on
    every line, so real numbers inside code are never touched.
    """
    head, body, tail = match.groups()
    lines = body.split("\n")
    # the last element is "" (text before the closing fence); ignore it when checking
    content = lines[:-1] if lines and lines[-1] == "" else lines
    if content and all(re.match(rf"{n}(?!\d)", ln) for n, ln in enumerate(content, 1)):
        content = [re.sub(r"^\d+", "", ln, count=1) for ln in content]
        lines = content + lines[len(content):]
        body = "\n".join(lines)
    return head + body + tail


def clean_code_numbers(text):
    return CODE_BLOCK.sub(_strip_block_numbers, text)


def load_doc(path):
    text = path.read_text(encoding="utf-8")
    first_line, _, body = text.partition("\n")
    source = first_line.replace("SOURCE:", "").strip()
    body = body.strip()
    cleaned = clean_code_numbers(body)
    print(f"{path.name}: {len(body):>6} -> {len(cleaned):>6} chars  (removed {len(body) - len(cleaned)})")
    return source, cleaned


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
