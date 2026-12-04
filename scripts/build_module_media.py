"""Generate all slide sources in one module, then convert PPTX to PDF."""
import argparse
import json
from pathlib import Path
import subprocess
from build_slides import build

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--module", required=True)
    parser.add_argument("--out", default="build/slides")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    sources = sorted((root / "modules").glob(f"{args.module}-*/{args.module}.*/slides/lecture.json"))
    if not sources:
        raise SystemExit("No slide sources found")
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    decks = []
    for source in sources:
        data = json.loads(source.read_text(encoding="utf-8"))
        path = out / f"{data['id']}-lecture.pptx"
        build(data, path)
        decks.append(path)
    subprocess.run(["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", str(out), *map(str, decks)], check=True)
    for path in decks:
        if not path.with_suffix(".pdf").is_file():
            raise SystemExit(f"Missing PDF for {path.name}")
    print(f"Generated {len(decks)} PPTX/PDF pairs in {out}")

if __name__ == "__main__":
    main()
