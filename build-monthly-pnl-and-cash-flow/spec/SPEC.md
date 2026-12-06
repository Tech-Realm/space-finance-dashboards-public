# build-monthly-pnl-and-cash-flow

Build a monthly P&L (revenue, COGS, gross margin, opex, EBITDA, net) and cash-flow statement from a transactions CSV

## Goal
Founders get a correct monthly P&L and cash-flow view from the bank/ledger export without a spreadsheet.

## Steps
1. Export transactions; map each to a type (keep a category->type map).
2. `fin.py pnl tx.csv`, `fin.py cashflow tx.csv --opening <cash>`.
3. Check: closing cash equals the bank balance; investigate differences.

## Edge cases
- Accrual vs cash: this is cash-basis unless you add accruals as rows.
- Refunds: negative revenue rows.

## Don'ts
- Don't mix currencies in one file.
