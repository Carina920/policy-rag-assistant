"""End-to-end eval: generated answers must contain expected facts or refuse."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "app"))
from ingest import load_corpus
from hybrid import HybridIndex
from answer import answer, REFUSAL

idx = HybridIndex(load_corpus(Path(__file__).parent.parent / "data"))
cases = [json.loads(l) for l in open(Path(__file__).parent / "golden.jsonl")]
cases = [c for c in cases if c.get("expect_answer_contains") or c.get("expect_refusal")]
passed = 0
for c in cases:
    a = answer(c["q"], c["role"], idx)
    if c.get("expect_refusal"):
        ok = REFUSAL in a
    else:
        ok = c["expect_answer_contains"].lower() in a.lower() and "[" in a
    passed += ok
    print(("PASS" if ok else "FAIL"), c["role"], c["q"][:55], "->", a[:80].replace("\n"," "))
print(f"\n{passed}/{len(cases)} passed ({passed/len(cases):.0%})")
