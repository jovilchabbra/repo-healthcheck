
#!/usr/bin/env python3
"""Check a repository for basic community-maintenance files."""

from pathlib import Path
import argparse

CHECKS = {
    "README.md": "Project documentation",
    "LICENSE": "License information",
    "CONTRIBUTING.md": "Contributor guidelines",
    "tests": "Automated test directory",
}


def inspect_repository(directory: Path) -> dict[str, bool]:
    """Check which recommended files exist."""
    return {
        name: (directory / name).exists()
        for name in CHECKS
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", default=".")
    args = parser.parse_args()

    directory = Path(args.directory).expanduser().resolve()

    if not directory.is_dir():
        parser.error(f"Not a directory: {directory}")

    results = inspect_repository(directory)

    print(f"Repository checklist: {directory}\n")

    for name, present in results.items():
        status = "OK" if present else "MISSING"
        print(f"[{status:7}] {name:16} {CHECKS[name]}")

    print(f"\n{sum(results.values())}/{len(results)} checks present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
