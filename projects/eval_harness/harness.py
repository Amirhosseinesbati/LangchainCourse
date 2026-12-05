"""Small offline evaluation core; exact metrics for a labeled teaching fixture."""
from dataclasses import dataclass
import argparse
import hashlib
import json
import unicodedata
from pathlib import Path


@dataclass(frozen=True)
class Result:
    retrieved: tuple[str, ...]
    citations: tuple[str, ...]
    answer: str | None


BASELINE = {
    "returns": Result(("R1",), ("R1",), "Returns are available for ten days."),
    "hours": Result(("R2",), ("R2",), "Support is open at 09:00."),
    "unknown": Result((), (), None),
}
CANDIDATE = {
    "returns": Result(("R1",), ("R1",), "Returns are available for seven days."),
    "hours": Result(("H1",), ("H1",), "Support is open at 09:00."),
    "unknown": Result((), (), None),
}


def score(case: dict, result: Result) -> dict:
    expected = frozenset(case["gold"])
    found, cited = frozenset(result.retrieved), frozenset(result.citations)
    recall = len(expected & found) / len(expected) if expected else None
    answer_exact = result.answer == case["answer"]
    # On a single accepted answer fixture, textual mismatch and bad attribution are distinct.
    citation_ok = cited == expected and cited <= found
    valid = answer_exact and citation_ok
    return {"id":case["id"], "recall":recall, "answer_exact":answer_exact,
            "citations_valid":citation_ok, "strict_success":valid}


def assert_separate_splits(training, holdout) -> None:
    def normalized(value):
        return " ".join(unicodedata.normalize("NFKC", value).casefold().split())

    def keys(rows):
        return ({row["group"] for row in rows},
                {normalized(row["question"]) for row in rows})

    train_groups, train_text = keys(training)
    test_groups, test_text = keys(holdout)
    if train_groups & test_groups or train_text & test_text:
        raise ValueError("group or normalized duplicate overlaps the holdout")


def evaluate(path: Path, outputs, *, run_name: str):
    raw = path.read_bytes()
    dataset = json.loads(raw)
    cases = dataset["cases"]
    ids = {x["id"] for x in cases}
    if not cases or len(ids) != len(cases) or ids != set(outputs):
        raise ValueError("one result per uniquely identified evaluation case is required")
    rows = [score(case, outputs[case["id"]]) for case in cases]
    return {"run":run_name, "dataset":dataset["version"], "split":dataset["split"],
            "sha256":hashlib.sha256(raw).hexdigest(),
            "strict_correct":sum(row["strict_success"] for row in rows),
            "total":len(rows), "rows":rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--variant",choices=["baseline","candidate"],default="candidate")
    args = parser.parse_args()
    outputs = BASELINE if args.variant == "baseline" else CANDIDATE
    print(json.dumps(evaluate(Path(__file__).with_name("cases.json"),outputs,run_name=args.variant),indent=2))


if __name__ == "__main__":
    main()
