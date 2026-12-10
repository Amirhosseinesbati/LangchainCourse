"""Check tracked text, optionally reachable commit snapshots; never print matches."""
import argparse
import subprocess
import sys

# Construct the pattern without storing any credential.
PATTERN = r"(^|[^[:alnum:]_-])aa-[[:alnum:]_-]{24,}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--history", action="store_true")
    args = parser.parse_args()
    commits = subprocess.check_output(["git", "rev-list", "--all"], text=True).splitlines() if args.history else ["HEAD"]
    if not commits:
        print("No commits to inspect.")
        return 2
    hits = 0
    for commit in commits:
        result = subprocess.run(["git", "grep", "-I", "-l", "-E", PATTERN, commit, "--"], capture_output=True, text=True)
        if result.returncode == 0:
            # Paths and contents are intentionally not printed.
            hits += len(result.stdout.splitlines())
        elif result.returncode != 1:
            print("Scan incomplete: git grep failed.")
            return 2
    print(f"Inspected {len(commits)} commit snapshot(s); suspected matches: {hits}.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
