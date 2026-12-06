# Evidence: publish-a-kpi-dashboard

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check publish-a-kpi-dashboard`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: kpi-html
    run: "mkdir -p outcome/out && python3 code/fin.py html outcome/fixtures/transactions.csv --cash 60000 --out outcome/out/kpi.html && grep -c '<tr><td>2026-' outcome/out/kpi.html"
    expect_stdout: "1"
  - name: kpi-has-runway
    run: "grep -o 'runway_months' outcome/out/kpi.html | head -1"
    expect_stdout: "runway_months"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:57 | static-html | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T10:12:32 | static-html | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T17:57:35 | static-html | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T17:57:35 | static-html | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T17:57:35 | static-html | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:09:11 | static-html | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:09:12 | static-html | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:09:12 | static-html | default | darwin-a8f040c2 | PASS | 0.12 |

## Inputs (fixtures)

- `outcome/fixtures/transactions.csv`
- `outcome/fixtures/unit.json`

