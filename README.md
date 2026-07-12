# git-history-explainer

A dependency-free CLI that turns structured commit records into a release narrative and change-risk summary.

## Quick start

```bash
python explain.py commits.json
```

Commit records can include a conventional subject, changed files, test evidence, and migration note. The tool counts change categories and affected files, and flags feature/fix changes lacking tests plus migration files without migration notes.

## Test

```bash
python -m unittest discover -v
```

## License

MIT.
