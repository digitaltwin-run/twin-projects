# Ticket 002: Fix the ruff findings that stop CI

## Goal

CI on `main` stops at `ruff check .` since ticket-001, so the tests do not run there. Fix the six
findings (one import, five long lines) without changing behaviour. The owner approved this change on
2026-12-26.

## Acceptance criteria

- [x] AC-01: `ruff check .` reports no findings.
- [x] AC-02: All tests pass.

## Validation

```bash
ruff check .
python -m pytest -q
```

## Not included

- Changes to the export contract or the ruff rules.
