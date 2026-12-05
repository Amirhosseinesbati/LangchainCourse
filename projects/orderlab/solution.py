"""Read orders from a JSON file and produce a validated summary."""
import argparse
import json
from pathlib import Path


def summarize(rows):
    totals, rejected, seen = {}, [], set()
    accepted = 0
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            rejected.append({"index": index, "reason": "not_object"})
            continue
        order_id, item, qty = row.get("id"), row.get("item"), row.get("quantity")
        if not isinstance(order_id, str) or not order_id.strip():
            reason = "invalid_id"
        elif not isinstance(item, str) or not item.strip():
            reason = "invalid_item"
        elif type(qty) is not int or qty <= 0:
            reason = "invalid_quantity"
        elif order_id.strip() in seen:
            reason = "duplicate_id"
        else:
            seen.add(order_id.strip())
            key = item.strip().lower()
            totals[key] = totals.get(key, 0) + qty
            accepted += 1
            continue
        rejected.append({"index": index, "reason": reason})
    return {"totals": totals, "accepted": accepted, "rejected": rejected}


def write_report(report, path):
    Path(path).write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path(__file__).with_name("orders.json"))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        parser.error("input must be a JSON array")
    report = summarize(rows)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if args.output:
        if args.output.resolve() == args.input.resolve():
            parser.error("output must be different from the source")
        write_report(report, args.output)


if __name__ == "__main__":
    main()
