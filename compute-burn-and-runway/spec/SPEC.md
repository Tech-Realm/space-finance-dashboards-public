# compute-burn-and-runway

Compute gross burn, net burn and months of runway from recent months' transactions and current cash

## Goal
We know how many months of cash are left at the current burn, and whether we're default-alive.

## Steps
1. `fin.py runway tx.csv --cash <bank balance> --months 3`.
2. Net burn excludes financing (loans/investment) by design.
3. Re-run monthly; alert below 6 months.

## Edge cases
- Lumpy months (annual payments): use --months 6.
- Profitable months: runway = None, default_alive = true.

## Don'ts
- Don't count committed-but-unreceived funding as cash.
