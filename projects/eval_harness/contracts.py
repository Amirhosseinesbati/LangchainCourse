"""Reproducible, offline evaluation contracts for a policy help desk."""
from collections import Counter
from math import ceil, isfinite
from random import Random
from statistics import mean


def calibrate(rows):
    """Compare order-normalized verdicts to a frozen, adjudicated label fixture.

    Rows are (gold winner identity, AB winner slot, BA winner slot). 'tie'
    is a valid slot/identity; disagreements count as unresolved, not as ties.
    """
    identities = {"A", "B", "tie"}
    slots_ab = {"first": "A", "second": "B", "tie": "tie"}
    slots_ba = {"first": "B", "second": "A", "tie": "tie"}
    rows = tuple(rows)
    if not rows:
        raise ValueError("calibration needs labeled examples")
    counts = Counter()
    for gold, ab, ba in rows:
        if gold not in identities or ab not in slots_ab or ba not in slots_ba:
            raise ValueError("invalid calibration label")
        a, b = slots_ab[ab], slots_ba[ba]
        counts["order_disagreements"] += a != b
        counts["resolved"] += a == b
        counts["correct_resolved"] += a == b == gold
        counts["ab_agrees"] += a == gold
    total, resolved = len(rows), counts["resolved"]
    return dict(counts, n=total, coverage=resolved / total,
                overall_agreement=counts["correct_resolved"] / total,
                resolved_agreement=counts["correct_resolved"] / resolved if resolved else None)


def evaluate_path(events, *, target_id, delivered_id):
    """Permission and relevance are separate from claimed outcome."""
    policy = {"read_case": "read", "save_draft": "write_draft"}
    permissions_ok = True
    prepared = False
    for tool, scope, status, case_id in events:
        allowed = policy.get(tool) == scope and tool in policy and case_id == target_id
        if status not in {"denied", "executed"}:
            raise ValueError("trace lacks a known final tool status")
        if status == "executed":
            permissions_ok = permissions_ok and allowed
            prepared |= allowed and tool == "save_draft"
    return {"permissions_ok": permissions_ok,
            "task_success": prepared and delivered_id == target_id}


def paired_delta(baseline, candidate, *, replicates=2_000, seed=17):
    """Percentile bootstrap using paired independent example or group scores."""
    if sorted(baseline) != sorted(candidate) or len(baseline) < 2:
        raise ValueError("use the same two or more independent IDs for both runs")
    if type(replicates) is not int or replicates < 100:
        raise ValueError("at least 100 resamples")
    for value in (*baseline.values(), *candidate.values()):
        if not isfinite(value):
            raise ValueError("unscorable value")
    differences = [candidate[key] - baseline[key] for key in sorted(baseline)]
    rng = Random(seed)
    dist = sorted(mean(rng.choices(differences, k=len(differences)))
                  for _ in range(replicates))
    return {"n": len(differences), "delta": mean(differences),
            "lo95": dist[ceil(.025 * replicates) - 1],
            "hi95": dist[ceil(.975 * replicates) - 1],
            "replicates": replicates, "seed": seed}
