"""Inventory every curriculum unit and compare stamped PDF/PPTX evidence."""
from hashlib import sha256
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("README.md","lesson-plan.md","teacher-guide.md","notes.fa.md",
          "notes.fa.pdf","references.md","exercises.md","solutions.md",
          "notebooks/lab.ipynb","slides/lecture.json","slides/lecture.pdf","slides/lecture.pptx")
MEDIA = ("notes.fa.pdf","slides/lecture.pdf","slides/lecture.pptx")


def command(*args):
    return subprocess.check_output(["git","-C",str(ROOT),*args])


def collect(ref=None):
    if ref:
        files = set(command("ls-tree","-r","--name-only",ref).decode().splitlines())
        def read(path):
            return command("show",f"{ref}:{path}")
    else:
        files = {p.relative_to(ROOT).as_posix()
                 for directory in ("docs","modules")
                 for p in (ROOT/directory).rglob("*") if p.is_file()}
        def read(path):
            return (ROOT/path).read_bytes()

    curriculum = re.findall(r"^- (M\d\d\.\d\d):", read("docs/curriculum.md").decode(),re.M)
    if len(curriculum) != 149 or len(set(curriculum)) != 149:
        raise ValueError("Curriculum must contain 149 distinct lesson IDs")
    unit_dirs = {}
    for path in sorted(files):
        match = re.match(r"^(modules/M\d\d-[^/]+/(M\d\d\.\d\d)-[^/]+)/README\.md$",path)
        if match:
            directory, unit = match.groups()
            if unit in unit_dirs:
                raise ValueError(f"duplicate lesson root: {unit}")
            unit_dirs[unit] = directory
    if set(unit_dirs) != set(curriculum):
        raise ValueError(f"lesson paths disagree with curriculum: {set(unit_dirs)^set(curriculum)}")

    evidence = {}
    for path in sorted(files, key=lambda p: (p.endswith("/media-manifest.json"), p)):
        if not re.fullmatch(r"docs/production/(?:media-manifest|M\d\d(?:-M\d\d)?-media-evidence)\.json",path):
            continue
        manifest=json.loads(read(path))["units"]
        global_rebuild=path.endswith("/media-manifest.json") and {r["id"] for r in manifest} == set(curriculum)
        if len({r["id"] for r in manifest}) != len(manifest):
            raise ValueError(f"duplicate lesson in {path}")
        for row in manifest:
            if row["id"] in evidence and not global_rebuild:
                raise ValueError(f'duplicate media evidence: {row["id"]}')
            evidence[row["id"]] = path,row
    if set(evidence) != set(curriculum):
        raise ValueError(f"media evidence disagrees with curriculum: {set(evidence)^set(curriculum)}")

    rows, discrepancies = [], []
    for unit in curriculum:
        directory = unit_dirs[unit]
        missing = [field for field in FIELDS if f"{directory}/{field}" not in files]
        if missing:
            raise ValueError(f"{unit}: missing {missing}")
        evidence_path, claim = evidence[unit]
        artifacts = {}
        for file in MEDIA:
            path = f"{directory}/{file}"
            data = read(path)
            stamp = {"sha256":sha256(data).hexdigest(),"bytes":len(data)}
            if not data.startswith(b"%PDF-" if file.endswith(".pdf") else b"PK"):
                raise ValueError(f"wrong media format: {path}")
            if stamp != claim["files"].get(path):
                discrepancies.append({"id":unit,"type":"artifact_hash","path":path})
            artifacts[file]=stamp
        for path, digest in claim.get("sources",{}).items():
            if path not in files or sha256(read(path)).hexdigest() != digest:
                discrepancies.append({"id":unit,"type":"source_hash","path":path})
        rows.append({"id":unit,"directory":directory,"evidence":evidence_path,"media":artifacts})
    return {"status":"draft_artifact_inventory","lessons":len(rows),
            "media_files":len(rows)*len(MEDIA),"units":rows,"discrepancies":discrepancies}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref",help="verify a complete git tree instead of worktree")
    parser.add_argument("--output",type=Path)
    args = parser.parse_args()
    evidence=collect(args.ref)
    if args.output:
        args.output.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n")
    print(f'{evidence["lessons"]} lesson bundles; {evidence["media_files"]} PDFs/PPTX; '
          f'{len(evidence["discrepancies"])} media/source hash discrepancies')
    for issue in evidence["discrepancies"]:
        print(issue)
    if evidence["discrepancies"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
