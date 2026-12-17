"""Retrieval + access-control eval (fast, no LLM calls).
Checks: expected section in top-4; refusal cases return no HR chunks / low score."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "app"))
from ingest import load_corpus
from hybrid import HybridIndex as Index

idx = Index(load_corpus(Path(__file__).parent.parent / "data"))
cases = [json.loads(l) for l in open(Path(__file__).parent / "golden.jsonl")]
passed = 0
for c in cases:
    hits = idx.search(c["q"], c["role"], k=4)
    if c.get("expect_refusal"):
        ok = all(ch.role == "employee" for _, ch in hits)
        # also: top hit should not contain the HR answer
    else:
        ok = any(c["expect_section"].lower() in ch.section.lower() for _, ch in hits)
    passed += ok
    print(("PASS" if ok else "FAIL"), c["role"], c["q"][:60],
          "->", [ch.section[:30] for _, ch in hits[:2]])
print(f"\n{passed}/{len(cases)} passed ({passed/len(cases):.0%})")
