"""Offline environment check for the introductory lesson."""
import sys


def supported_python(version: tuple[int, int]) -> bool:
    return (3, 12) <= version < (3, 14)


def main() -> int:
    version = (sys.version_info.major, sys.version_info.minor)
    print(f"Python {version[0]}.{version[1]}")
    if not supported_python(version):
        print("Use Python 3.12 or 3.13 for this course baseline.")
        return 1
    print("Python baseline OK. No API key or network request needed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
