"""Validate staging hashes and copy only expected generated media into the repo."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("staging")
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    staging=Path(args.staging).resolve()
    manifest_rel=Path("docs/production/media-manifest.json")
    manifest=json.loads((staging/manifest_rel).read_text(encoding="utf-8"))
    current=subprocess.check_output(["git","rev-parse","HEAD"],cwd=root,text=True).strip()
    if manifest["source_commit"] != current or manifest["status"]!="draft":
        raise SystemExit("Staging does not match checked-out source commit")
    units={p.parent.name.split("-")[0]:p.parent.relative_to(root) for p in (root/"modules").glob("M*/M*.*/notes.fa.md")}
    if len(manifest["units"])!=len(units) or {r["id"] for r in manifest["units"]}!=set(units):
        raise SystemExit("Invalid unit coverage")
    approved=[]
    for record in manifest["units"]:
        rel=units[record["id"]]
        expected_sources={str(rel/"notes.fa.md"),str(rel/"references.md"),str(rel/"slides/lecture.json")}
        expected_files={str(rel/"notes.fa.pdf"),str(rel/"slides/lecture.pptx"),str(rel/"slides/lecture.pdf")}
        if set(record["sources"])!=expected_sources or set(record["files"])!=expected_files:
            raise SystemExit("Unexpected manifest paths")
        for path,digest in record["sources"].items():
            if sha(root/path)!=digest: raise SystemExit("Source changed")
        for path,metadata in record["files"].items():
            source=staging/path
            if not source.resolve().is_relative_to(staging) or not source.is_file() or source.is_symlink():
                raise SystemExit("Unsafe staging path")
            if sha(source)!=metadata["sha256"] or source.stat().st_size!=metadata["bytes"]:
                raise SystemExit("Invalid media hash")
            approved.append(path)
    for path in approved:
        target=root/path
        if not target.resolve().is_relative_to(root): raise SystemExit("Unsafe destination")
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(staging/path,target)
    shutil.copyfile(staging/manifest_rel,root/manifest_rel)
    subprocess.run(["git","add","--",*approved,str(manifest_rel)],cwd=root,check=True)
    print(f"Staged {len(approved)} verified draft media files and manifest")


if __name__=="__main__":
    main()
