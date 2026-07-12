#!/usr/bin/env python3
"""Summarize commit records into a release narrative and risk cues."""
import argparse
import json
from collections import Counter
from pathlib import Path


def summarize(commits):
    kinds, files, risks = Counter(), Counter(), []
    for commit in commits:
        subject = commit.get("subject", "")
        kind = subject.split(":", 1)[0] if ":" in subject else "other"
        kinds[kind] += 1
        files.update(commit.get("files", []))
        if any(path.endswith((".sql", "migration.py")) for path in commit.get("files", [])) and not commit.get("migration_note"):
            risks.append({"sha": commit.get("sha"), "kind": "migration-without-note"})
        if kind in {"feat", "fix"} and not commit.get("tests"):
            risks.append({"sha": commit.get("sha"), "kind": "change-without-test"})
    return {"commits": len(commits), "categories": dict(kinds), "files": dict(files), "risks": risks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("commits")
    args = parser.parse_args()
    print(json.dumps(summarize(json.loads(Path(args.commits).read_text())), indent=2))


if __name__ == "__main__":
    main()
