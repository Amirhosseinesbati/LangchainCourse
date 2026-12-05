"""Private-by-design, local observability exercise; no network exporter."""
import argparse
from collections import Counter
from dataclasses import dataclass
import json
from time import perf_counter
from uuid import uuid4

from .window import Outcome, summarize

VERSIONS = {"v1", "v2"}
FAILURES = {"missing_evidence", "unavailable"}


@dataclass(frozen=True)
class Span:
    trace_id: str
    span_id: str
    parent_id: str
    node: str
    status: str
    duration_ms: float
    version: str


def instrument(nodes, *, version, clock=perf_counter):
    """Run named zero-argument steps, excluding exception text from telemetry."""
    if version not in VERSIONS:
        raise ValueError("unapproved version label")
    if set(nodes) != {"lookup", "format"}:
        raise ValueError("invalid pipeline")
    trace_id, root_id = uuid4().hex, uuid4().hex
    spans = []
    trace_started = clock()
    for node in ("lookup", "format"):
        start = clock()
        try:
            nodes[node]()
        except Exception:
            state = "error"
        else:
            state = "ok"
        spans.append(Span(trace_id, uuid4().hex, root_id, node, state,
                          round((clock()-start)*1000,3), version))
        if state != "ok":
            break
    outcome = Outcome(trace_id, state, round((clock()-trace_started)*1000,3))
    return outcome, spans


def dashboard(events, *, start, end, min_samples=10):
    """UTC epoch seconds; a half-open window excludes the adjacent interval."""
    if not start < end:
        raise ValueError("invalid window")
    rows = [item for timestamp, item in events if start <= timestamp < end]
    return summarize(rows, min_samples=min_samples)


def feedback_summary(entries):
    """Map reviewed local failure codes to synthetic regression fixture families."""
    names = {"missing_evidence": "unknown-policy", "unavailable": "empty-index"}
    counts = Counter(names[row["failure"]] for row in entries
                     if row.get("approved") is True and row.get("failure") in FAILURES)
    return dict(sorted(counts.items()))


def promotion(baseline, candidate, *, approved, minimum=4):
    """Pure decision; cannot deploy or change the current prompt."""
    if (type(minimum) is not int or minimum < 1 or baseline.keys() != candidate.keys()
            or len(baseline) < minimum):
        return "insufficient_holdout"
    if any(type(x) is not bool for x in (*baseline.values(), *candidate.values())):
        raise ValueError("binary gate requires boolean outcomes")
    if any(baseline[k] and not candidate[k] for k in baseline):
        return "regression"
    if not any(candidate[k] and not baseline[k] for k in candidate):
        return "no_gain"
    return "eligible_for_reviewed_promotion" if approved is True else "awaiting_review"


def demo():
    def unavailable():
        raise RuntimeError("fixture-only message excluded from report")

    versions = {"a":True, "b":False, "c":True, "d":True}
    outcomes = [instrument({"lookup": lookup, "format":lambda: None}, version="v1")
                for lookup in (lambda: None, unavailable)]
    return {"window": dashboard([(1, outcomes[0][0]),(2,outcomes[1][0])],
                                start=1,end=3,min_samples=2),
            "failed_nodes": [span.node for _, spans in outcomes for span in spans
                             if span.status == "error"],
            "regression_families": feedback_summary([{"failure":"unavailable","approved":True}]),
            "promotion":promotion(versions, versions | {"b":True}, approved=False)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    print(json.dumps(demo(), indent=2))
