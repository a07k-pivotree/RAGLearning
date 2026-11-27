# Notes

## Day 3: chunk-size experiment

Corpus: 13 Fluent Commerce docs (order lifecycle / orchestration). Overlap fixed at 40 words.
Run with `CHUNK_WORDS=<n> python chunk.py` (default 350).

| CHUNK_WORDS | Chunks | Avg words/chunk | How the chunks felt |
|---|---|---|---|
| 150 | 100 | 143 | Very focused, but ideas get cut off. A sample chunk was just a slice of a workflow table with no heading, so it is hard to tell what it describes. The 32 chunks for doc_01 alone would crowd out other docs in top-k search. |
| 350 (chosen) | 42 | 287 | Best balance. Most chunks hold one complete idea with its heading nearby. Mid-sentence cuts happen at the edges, and the 40-word overlap covers them. |
| 700 | 23 | 491 | Fewer, richer chunks, but they mix topics. One sample started in the middle of a workflow table and ended in an unrelated "Order Type Naming Constraint" section. Too much noise per chunk would dilute the answer. |

Short docs (the three glossary pages) are a single chunk at every size, so chunk size only matters for the long pages.

## Cleanup done before chunking

- Removed the site menu/header, images, and login-wall pages (in `fetch_docs.py`).
- Removed the author/contributors block and the trailing "Explore This Category" link.
- First attempt cut everything after the author block, which silently deleted sample payloads on long pages
  (doc_01 dropped from ~30k to ~11k chars). Spotted it from the size change and fixed the regex to remove
  only the block itself.

## Known issues to revisit

- Chunking is by words, so Markdown tables flatten into one line of `|` separators and chunks can start
  mid-table. A heading-aware or table-aware splitter would help.
- Code blocks keep their line numbers (`1{ 2 "name": ...`), which is noise for embeddings.
- The "Author / Changed on" metadata lines remain at the top of the first chunk of each doc.

## Day 4: embeddings

- Model: `gemini-embedding-2` (docs prefixed `title: none | text: ...`, queries `task: search result | query: ...`); `gemini-embedding-001` also exists as fallback.
- Vector length: 3072 numbers per chunk (42 chunks, `embeddings.json` is about 1.9 MB, git-ignored, regenerate with `python embed.py`).
- Surprise: the cake question still scored 0.54 (real questions 0.75-0.82), and its top hits were stack-trace chunks full of JSON line numbers (doc_01_010/011), so the Day 3 "code samples keep line numbers" issue shows up in search as junk that matches everything weakly.

Similarity check (`python check_similarity.py`): "What is an orchestration event?" -> glossary page first (0.823). "How does a workflow run a ruleset?" -> ruleset glossary first (0.747).
Top result that looks wrong: "How do I name a workflow?" ranks `create-an-empty-workflow` (0.742) above `workflow-naming-convention` (0.723), because the chunk there restates the naming rule. Not wrong exactly, but the dedicated page should win. Also "How does a workflow run a ruleset?" has the generic entities page at #3 (0.689).
