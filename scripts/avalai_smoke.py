"""Optional interactive one-request smoke test; never stores credentials."""
from getpass import getpass
import logging
import os
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from shared.avalai import settings
from shared.m03_prompting import request_text


def main():
    if not sys.stdin.isatty():
        print("Use an interactive local terminal.")
        return 2
    if input("Send ONE paid AvalAI request (up to 120 completion tokens)? Type YES: ") != "YES":
        print("Cancelled; no request sent.")
        return 0
    key = getpass("Temporary AvalAI key (not stored): ").strip()
    if not key:
        print("No key; cancelled.")
        return 2
    logging.disable(logging.CRITICAL)
    try:
        # Explicit environment mapping: no unrelated provider credentials are read.
        cfg = settings({
            "AVALAI_LIVE":"1",
            "AVALAI_API_KEY":key,
            "AVALAI_BASE_URL":os.environ.get("AVALAI_BASE_URL","https://api.avalai.ir/v1"),
            "AVALAI_MODEL":os.environ.get("AVALAI_MODEL","gpt-4.1-mini"),
        })
        result = request_text(cfg, "Reply with the single word OK.")
        print("PASS: nonempty completed text received." if result.strip() else "FAIL: empty text.")
        return 0
    except Exception as exc:
        # Never print exception details, request data, headers or secrets.
        status = getattr(exc, "status_code", None)
        print(f"FAIL: {type(exc).__name__}; HTTP status={status if isinstance(status,int) else 'unknown'}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
