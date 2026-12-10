"""Versioned toy result with frozen paired IDs, no external/model calls."""
import hashlib
import json
from .benchmark import CASES, DOCS, ALIASES, compare


def evidence():
    data = json.dumps({"docs":DOCS,"cases":CASES,"aliases":ALIASES},
                      ensure_ascii=False,sort_keys=True).encode()
    report = compare()
    return dict(method="exact-token-overlap-v1", budget={"top_k":1,"retrieval_calls_per_case":1},
                corpus_hash=hashlib.sha256(data).hexdigest(),
                improvement=sum(not x["baseline_hit"] and x["alias_hit"] for x in report["rows"]),
                regression=sum(x["baseline_hit"] and not x["alias_hit"] for x in report["rows"]),
                limitation="aliases and sample are hand-designed; no generalization or paper-score claim",
                **report)


if __name__ == "__main__":
    print(json.dumps(evidence(),ensure_ascii=False,indent=2))
