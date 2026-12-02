# run_questions.py - run every question in questions.json through rag.ask() and report.
# Usage: python run_questions.py [--full]   (--full prints whole answers)
import json
import sys
import time
from pathlib import Path

import rag

full = "--full" in sys.argv
questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
print(f"LLM model: {rag.LLM_MODEL} | MIN_SCORE: {rag.MIN_SCORE} | TOP_K: {rag.TOP_K}\n")

bad = 0
PAUSE = 4.5   # free tier allows 15 generation requests per minute
for item in questions:
    time.sleep(PAUSE)
    r = rag.ask(item["q"])
    answered = r["found_in_context"]
    ok = answered == item["should_answer"]
    bad += not ok

    exp = item.get("expected_source")
    src_note = ""
    if exp:
        exp = [exp] if isinstance(exp, str) else exp          # a list means any of these pages is fine
        in_top = any(u in r["retrieved_urls"] for u in exp)
        cited = any(u in r.get("source_urls", []) for u in exp)
        src_note = f" | exp_src_in_top{len(r['retrieved_urls'])}={in_top} cited={cited}"

    print(f"[{'OK ' if ok else 'BAD'}] top={r['top_score']:.3f} found={answered} expected={item['should_answer']}{src_note} | {item['q']}")
    text = r["answer"].replace("\n", " ")
    print("      A:", text if full else text[:300])
    print("      retrieved:", r["retrieved"], "| cited:", r["sources"], r.get("warning", ""))

print(f"\n{len(questions) - bad}/{len(questions)} behaved as expected")
