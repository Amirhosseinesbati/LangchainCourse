"""Start with the deterministic baseline and exact accuracy."""
import json
from pathlib import Path
data=json.loads(Path(__file__).with_name("tickets.json").read_text(encoding="utf-8"))

def baseline(text):
    # TODO: implement keyword classification.
    raise NotImplementedError

def accuracy(expected, predicted):
    # TODO: missing/invalid predictions stay in the denominator.
    raise NotImplementedError
