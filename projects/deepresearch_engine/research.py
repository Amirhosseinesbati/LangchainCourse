"""Small, deterministic research pipeline: read approved corpus and cite evidence."""
from dataclasses import dataclass
import argparse
import json
import re
from typing import Iterable


@dataclass(frozen=True)
class Evidence:
    source: str
    version: str
    topic: str
    excerpt: str


DEFAULT_CORPUS = (
    Evidence("COURSE-01", "v1", "retrieval",
             "Report a provenance identifier and version with each retrieved excerpt."),
    Evidence("COURSE-02", "v1", "budget",
             "Decrement the retrieval allowance before each actual lookup."),
    Evidence("COURSE-03", "v1", "review",
             "When support is missing, preserve the gap and stop before publishing."),
)
TOPIC = re.compile(r"[a-z][a-z0-9-]{0,31}$")


def lookup(corpus, topic) -> Evidence | None:
    return next((row for row in corpus if topic == row.topic), None)


def research(requested: Iterable[str], budget: int, corpus=DEFAULT_CORPUS) -> dict:
    if type(budget) is not int or not 0 <= budget <= 20:
        raise ValueError("budget must be an integer from 0 to 20")
    plan = tuple(dict.fromkeys(requested))
    if not plan or any(not TOPIC.fullmatch(topic) for topic in plan) or len(plan) > 20:
        raise ValueError("provide 1–20 unique valid topics")
    if len({(row.source,row.version) for row in corpus}) != len(corpus):
        raise ValueError("corpus contains ambiguous source/version pairs")
    claims, events, missing = [], [], []
    for topic in plan:
        if len(events) == budget:
            missing.append({"topic": topic, "reason": "budget"})
            continue
        row = lookup(corpus, topic)
        events.append({"topic": topic, "found": row is not None})
        if row is None:
            missing.append({"topic": topic, "reason": "no_evidence"})
        else:
            claims.append({"topic": topic, "source": row.source, "version": row.version, "quote": row.excerpt})
    report = {"status": "incomplete" if missing else "complete", "claims": claims,
              "lookup_count": len(events), "events": events, "gaps": missing}
    verify_citations(report, corpus)
    return report


def verify_citations(report, corpus=DEFAULT_CORPUS):
    valid = {(row.topic, row.source, row.version, row.excerpt) for row in corpus}
    for claim in report["claims"]:
        key = (claim["topic"], claim["source"], claim["version"], claim["quote"])
        if key not in valid:
            raise ValueError("citation violated corpus contract")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topics", nargs="+", required=True)
    parser.add_argument("--budget", type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(research(args.topics, args.budget), indent=2))


if __name__ == "__main__":
    main()
