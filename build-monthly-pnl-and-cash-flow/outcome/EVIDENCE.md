# Evidence: build-monthly-pnl-and-cash-flow

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check build-monthly-pnl-and-cash-flow`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: finance-selftest
    run: "python3 code/fin.py selftest outcome/fixtures"
    expect_regex: "RESULT OK"
  - name: pnl-cli
    run: "python3 code/fin.py pnl outcome/fixtures/transactions.csv"
    expect_regex: "\"gross_margin_pct\": 66.7"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T10:12:29 | stdlib | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:57:31 | stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:57:31 | stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T17:57:31 | stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T18:09:10 | stdlib | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:09:10 | stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T18:09:11 | stdlib | default | darwin-a8f040c2 | PASS | 0.24 |

## Inputs (fixtures)

- `outcome/fixtures/transactions.csv`
- `outcome/fixtures/unit.json`

