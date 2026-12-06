# Evidence: compute-burn-and-runway

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check compute-burn-and-runway`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: runway
    run: "python3 code/fin.py runway outcome/fixtures/transactions.csv --cash 60000"
    expect_regex: "\"runway_months\": 32.1"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:57 | stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T10:12:30 | stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:57:34 | stdlib | default | darwin-a8f040c2 | PASS | 1.36 |
| 2026-12-04T17:57:34 | stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:57:34 | stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:09:11 | stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:09:11 | stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:09:11 | stdlib | default | darwin-a8f040c2 | PASS | 0.14 |

## Inputs (fixtures)

- `outcome/fixtures/transactions.csv`
- `outcome/fixtures/unit.json`

