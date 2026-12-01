# run_questions.py - run every question in questions.json through rag.ask() and report.
import json
from pathlib import Path

import rag

questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
print(f"LLM model: {rag.LLM_MODEL} | MIN_SCORE: {rag.MIN_SCORE} | TOP_K: {rag.TOP_K}\n")

for item in questions:
    r = rag.ask(item["q"])
    answered = r["found_in_context"]
    ok = answered == item["should_answer"]
    print(f"[{'OK ' if ok else 'BAD'}] top_score={r['top_score']:.3f} found={answered} expected={item['should_answer']} | {item['q']}")
    print("      A:", r["answer"].replace("\n", " ")[:300])
    print("      sources:", r["sources"], "| urls:", len(r.get("source_urls", [])), r.get("warning", ""))
