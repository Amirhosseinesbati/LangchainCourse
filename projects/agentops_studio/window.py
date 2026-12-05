"""Local SLI fixture: one validated terminal outcome per request."""
from collections import Counter
from dataclasses import dataclass
from math import ceil, isfinite


@dataclass(frozen=True)
class Outcome:
    request_id: str
    status: str
    latency_ms: float


def summarize(outcomes, *, latency_target_ms=800, good_ratio_target=.99, min_samples=10):
    if (not isfinite(latency_target_ms) or latency_target_ms <= 0
            or not 0 < good_ratio_target <= 1 or type(min_samples) is not int or min_samples < 1):
        raise ValueError("invalid SLO contract")
    terminal = {}
    for item in outcomes:
        if (not item.request_id or item.status not in {"ok", "error", "timeout"}
                or not isfinite(item.latency_ms) or item.latency_ms < 0):
            raise ValueError("invalid terminal outcome")
        old = terminal.setdefault(item.request_id, item)
        if old != item:
            raise ValueError("conflicting outcome for one request")
    n = len(terminal)
    if n == 0:
        return {"requests": 0, "p95_ms": None, "good_ratio": None, "state": "no_data"}
    counts = Counter(item.status for item in terminal.values())
    durations = sorted(item.latency_ms for item in terminal.values())
    good = sum(item.status == "ok" and item.latency_ms <= latency_target_ms
               for item in terminal.values())
    return {"requests": n, "errors": counts["error"], "timeouts": counts["timeout"],
            "p95_ms": durations[ceil(.95*n)-1], "good_ratio": good/n,
            "state": ("insufficient_data" if n < min_samples else
                      "breach" if good/n < good_ratio_target else "within_target")}
