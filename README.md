# Repo Healthcheck

A small, dependency-free Python command-line tool that checks whether a software
repository has a few useful community and maintenance files.

## What it checks

- `README.md` — basic project documentation
- `LICENSE` — license information
- `CONTRIBUTING.md` — contributor guidance
- `tests/` — a place for automated tests

This is a lightweight checklist, not a quality or security audit.

## Requirements

- Python 3.9+

## Usage

Run this from the root of the repository you want to inspect:

```bash
python repo_healthcheck/check.py .
```

Or provide another directory:

```bash
python repo_healthcheck/check.py /path/to/project
```

## Development

Run the tests with:

```bash
python -m unittest discover -s tests
```

## Status

New starter project. It has not yet been adopted or independently validated
by other projects. Contributions and suggestions are welcome.
