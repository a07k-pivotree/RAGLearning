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

## Day 5: line-number cleanup + Chroma

**Cleaner (`clean_code_numbers` in chunk.py).** The Day 5 brief assumed line numbers sit on their own lines. They don't: the scraped pages glue
the number to the start of each code line (`1{`, `2  "id": ...`, and a bare `15` for empty lines). All 13 code blocks in the corpus count 1..N in order,
so the cleaner only strips a leading number inside a fenced block, and only when the whole block is numbered 1..N. Real numbers such as
`"lineNumber": 42` are untouched (checked).

Before/after characters: docs without code blocks lost 0 chars (8 of 13 docs). doc_01 29,929 -> 28,892 (-3.5%), doc_03 11,222 -> 11,044,
doc_05 3,155 -> 3,148, doc_08 4,200 -> 4,139. No big drops, so it is not over-deleting.

Chunk count: 42 -> **40** (line numbers were being counted as words). The stack-trace chunks (old doc_01_010/011) are gone from the cake question's top hits.
But the cake score did not move (0.538 -> 0.537): the line numbers were not what made it score ~0.54. That is simply the floor for this model on an unrelated question.
"How do I name a workflow?" is unchanged (create-an-empty-workflow 0.743 still above workflow-naming-convention 0.723).

**Chroma.** `store.py` -> `chroma_db/` (collection `oms_docs`, cosine, 40 chunks, no hnsw warnings on chromadb 1.5.9). `query_chroma.py` works in a new process without re-storing.
Its scores match the hand-made numpy search to 3 decimals, so storage and querying are correct.

## Day 6: generation (rag.py)

`python rag.py` retrieves the top 4 chunks, asks the model to answer using ONLY them (JSON: answer / sources / found_in_context),
refuses when the best score is below `MIN_SCORE`, and checks that every cited chunk id was really retrieved.
`python run_questions.py` runs `questions.json` (8 questions) and prints OK/BAD per question.

**Model.** The brief said `gemini-3.8-flash` ("same as llm_test.py"), but llm_test.py uses `gemini-3.5-flash-lite`. `gemini-3.8-flash` and `gemini-3.5-flash`
returned 503 "high demand" / 504 on every call today (flash-lite answered in ~0.5 s each time), so all results below are on **gemini-3.5-flash-lite**,
which is now the default. Override with `LLM_MODEL=...`. `rag.py` also retries once on a 503.

**Results, first run (MIN_SCORE 0.60):** all 8 correct.

| Question | Top score | found_in_context | Expected | Correct? |
|---|---|---|---|---|
| What is an orchestration event? | 0.823 | True | answer | yes |
| How does a workflow run a ruleset? | 0.747 | True | answer | yes (thin, see below) |
| How do I name a workflow? | 0.743 | True | answer | yes |
| What is a cross-workflow event? | 0.849 | True | answer | yes |
| What does the Order Management Experience (OMX) do? | 0.781 | True | answer | yes |
| How do I bake a cake? | 0.537 | False | refuse | yes (blocked by score guard) |
| What is the capital of France? | 0.514 | False | refuse | yes (blocked by score guard) |
| How do I set up UAE tax rules in Fluent? | 0.615 | False | refuse | yes (**passed** the 0.60 guard, the model refused it) |

No hallucination and no wrong refusal. The UAE question is the interesting one: grep confirms the 13 pages never mention UAE, tax, VAT or GST, yet retrieval
scored it 0.615, above my starting threshold. Only the prompt stopped it. I also ran the 3 refuse questions with the guard switched off (`MIN_SCORE=0`):
the model said "I don't know" on all three, so the prompt works on its own and the threshold is a second layer.

**Tuning MIN_SCORE (once).** Refuse questions topped out at 0.615; answer questions bottomed out at 0.743. Picked the midpoint, **0.68**.
Re-ran all 8: still 8/8, and UAE is now also blocked by the score guard. Caveat: 8 questions is tiny, and the gap on the answer side is only 0.06,
so a real in-scope question with a vaguer phrasing might score under 0.68 and be wrongly refused. Needs a proper eval in Month 2.

**Citation checked by hand.** "What is an orchestration event?" cites doc_09_000. data/doc_09.md says: "An event of type ORCHESTRATION intended to execute a Ruleset in
a Workflow when processed by the Workflow Engine" and the answer matches. The naming answer matches doc_06 (25 characters, A-Za-z, ISO/IEC 646, uppercase snake case)
and doc_08 (18-character limit for the ORDER entitySubtype).

**Failure / weak spot.** "How does a workflow run a ruleset?": the top retrieved chunk was doc_10_000 (the Ruleset definition) but the model cited only doc_09_000
(Orchestration Event). The answer is correct but thin: it explains how an event triggers a ruleset, and never says what a ruleset is. Retrieval was fine,
the model just chose one chunk. Also, "How do I name a workflow?" cites 4 chunks from 3 pages, one of them (order-workflow-templates-overview) is only loosely related.

**Other:** a first one-liner test crashed with "client has been closed" because I created `genai.Client()` inline without keeping a reference. Keep the client in a variable.

## Day 7: fix thin answer, check tables, grow the test set

Model for everything below: gemini-3.5-flash-lite, temperature 0. Free tier allows 15 generation requests/min, so `run_questions.py` now pauses 4.5 s per question.

### Part 1: the thin ruleset answer

**Cause.** Not "buried definition": the doc_10 chunk is short (79 words), starts with "A Ruleset defines a specific business logic task...", and was the top hit (0.747).
The question asks *how* a workflow runs a ruleset, not *what* a ruleset is. doc_09 says "intended to execute a Ruleset in a Workflow", which answers the "how" directly,
and the prompt says "keep the answer short". So the model answered what was asked and skipped the definition. The earlier "thin" judgment was partly my expectation, not a clear bug.

**Changes tried** (all 8 questions re-run after each; pass/fail stayed 8/8 every time, so a pass/fail check would have hidden everything below):

| Change | What happened to the ruleset answer | Other answers |
|---|---|---|
| A: prompt rule "If the question uses a technical term, first explain it" (k=4) | Still no ruleset definition; it explained "orchestration event" instead | Wording changed on 4 of 5 answers; naming answer gained the `entityType::entitySubtype` format |
| B: TOP_K 4 -> 6 (with A) | Defined ruleset and cited doc_10 + doc_02 + doc_09 | Naming answer opened with a definition of "Workflow", cited 6 chunks incl. unrelated ones, dropped the 25-char rule |
| B alone (k=6, no A) | No change: cites doc_09 only | none |

**One run is not enough.** Even at temperature 0 the same question gave different answers run to run (A+B gave a ruleset definition on 2 of 4 repeats). So I measured 6 runs per config:

| Config | Answer defines "ruleset" | Naming answer keeps the 25-char rule |
|---|---|---|
| baseline (k=4, no rule) | 0/6 | 6/6 |
| A only | 0/6 | 5/6 |
| B only | 0/6 | 5/6 |
| A+B | 2/6 | 4/6 |

**Decision: kept neither.** A+B gains 2/6 on the target and loses 2/6 on another question, so it is a trade, not a fix, and costs more tokens. `rag.py` is back to the baseline prompt and TOP_K = 4.
Lesson: temperature 0 is not deterministic, so an answer change needs repeated runs before I believe it. This goes into the Month 2 evals.

### Part 2: tables

Tables in `data/` are readable Markdown (doc_04, doc_05, doc_08, doc_12). They flatten into one long line of `|` separators only after `chunk.py` joins words,
and a chunk can start mid-table (doc_08_001 begins in the middle of the Workflow schema table). I wrote 2 questions whose answers live only in a table row:

- "What is the maximum length of a workflow description?" -> "300 characters" (doc_08 schema table). Correct, cited doc_08_001, score 0.763.
- "In the pre-order workflow example, what happens when an order is in the HOLD status?" -> moved to Hold until released, plus an email to the customer (doc_04 table). Correct, cited doc_04_001, score 0.737.

**Tested, not a problem for now.** Left alone: no data or chunking changed, so no rebuild was needed (still 40 chunks, MIN_SCORE not affected). Both questions are now in questions.json (`"table": true`).
Caveat: only 2 tables tried, both with short rows.

### Part 3: 15 questions (9 should answer, 6 should refuse)

"Exp. source in top 4" = retrieval found the right page. "Cited" = the model actually used it. Result 14/15.

| # | Question | Top score | found | Exp. source in top 4 | Cited | Correct? |
|---|---|---|---|---|---|---|
| 1 | What is an orchestration event? | 0.823 | yes | yes | yes | yes |
| 2 | How does a workflow run a ruleset? | 0.747 | yes | yes | **no** | yes, but thin |
| 3 | How do I name a workflow? | 0.743 | yes | yes | yes | yes |
| 4 | What is a cross-workflow event? | 0.849 | yes | yes | yes | yes |
| 5 | What does OMX do? | 0.781 | yes | yes | yes | yes |
| 6 | What are glossary terms? (vague) | 0.703 | **no** | yes | no | **NO: wrongly refused** |
| 7 | Tell me about workflows. (vague) | 0.765 | yes | yes | yes | yes |
| 8 | Max length of a workflow description? (table) | 0.763 | yes | yes | yes | yes |
| 9 | Pre-order workflow, HOLD status? (table) | 0.737 | yes | yes | yes | yes |
| 10 | How do I bake a cake? | 0.537 | no | n/a | n/a | yes (score guard) |
| 11 | Capital of France? | 0.514 | no | n/a | n/a | yes (score guard) |
| 12 | UAE tax rules in Fluent? | 0.615 | no | n/a | n/a | yes (score guard) |
| 13 | Configure SSO for Fluent Store users? | 0.683 | no | n/a | n/a | yes (**model** refused; just above 0.68) |
| 14 | Price of a Fluent Commerce licence? | 0.672 | no | n/a | n/a | yes (score guard, barely) |
| 15 | Who won the 2018 World Cup? | 0.485 | no | n/a | n/a | yes (score guard) |

(Out-of-scope topics verified absent from data/ with grep: UAE/tax, SSO/Okta/SAML, pricing/licence, football.)

**Failure split.** Retrieval found the expected page for 9/9 in-scope questions. Both misses were on the generation side: #6 (refused) and #2 (right chunk retrieved, not cited, no definition).

**Threshold.** Out-of-scope questions that use Fluent words score high: SSO 0.683 and licence 0.672 sit right at the 0.68 line, while the lowest real answer is 0.737.
The gap is now about 0.05, smaller than the 0.06 I worried about on Day 6. The wrongly refused question (#6, 0.703) was above the threshold, so the **threshold did not cause it**; the model did, 5 of 5 repeats.
Lowering the threshold would not help; raising it to the 0.71 midpoint would block SSO by score but risks real questions near 0.74. **Kept at 0.68.**
The score guard alone would not have caught SSO (0.683); only the prompt's "I don't know" rule did. Both layers are needed.

### What still fails

- **"What are glossary terms?"** is refused every time although retrieval finds the glossary pages. The pages only carry the tagline "Terminology that will help you understand the content better" and never define the term in the body, so the refusal is defensible, but a user would expect an answer. Unfixed.
- **Ruleset answer** still cites doc_09 and never says what a ruleset is (0/6 on the baseline).
- **Cosine scores cannot separate in-domain-sounding out-of-scope questions** (SSO 0.683, licence 0.672) from real ones (0.737). The 0.68 threshold is a weak guard.
- **Non-deterministic at temperature 0**, so single-run results are unreliable.
