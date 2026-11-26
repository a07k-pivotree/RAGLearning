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
