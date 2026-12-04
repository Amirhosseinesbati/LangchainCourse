"""Start with a normal JSON list. Implement the exercise before reading solution."""
import json
from pathlib import Path

rows = json.loads(Path(__file__).with_name("orders.json").read_text(encoding="utf-8"))

def summarize(rows):
    # TODO: normalize names, validate quantity and ID, reject duplicate IDs,
    # then count accepted rows and collect rejection reasons.
    raise NotImplementedError

if __name__ == "__main__":
    print(summarize(rows))
