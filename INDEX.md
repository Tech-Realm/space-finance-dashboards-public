<!-- lp:generated:start -->
# Finance dashboards (P&L, cash flow, runway, unit economics, KPIs) (public packs): pack index

Space `finance-dashboards-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### build-monthly-pnl-and-cash-flow 1.0.0

Build a monthly P&L (revenue, COGS, gross margin, opex, EBITDA, net) and cash-flow statement from a transactions CSV

Goal: Founders get a correct monthly P&L and cash-flow view from the bank/ledger export without a spreadsheet.

- path: `build-monthly-pnl-and-cash-flow/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib · reliability 8/8

### compute-burn-and-runway 1.0.0

Compute gross burn, net burn and months of runway from recent months' transactions and current cash

Goal: We know how many months of cash are left at the current burn, and whether we're default-alive.

- path: `compute-burn-and-runway/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via stdlib · reliability 8/8

### publish-a-kpi-dashboard 1.0.0

Publish a KPI dashboard (runway tiles + monthly revenue/EBITDA/net cash table) as one static, responsive HTML page

Goal: The owner or a client opens one page and sees runway and monthly KPIs, self-hosted.

- path: `publish-a-kpi-dashboard/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via static-html · reliability 8/8

### self-host-metabase 1.0.0

Self-host Metabase OSS with a Postgres app DB behind localhost for KPI dashboards (AGPL-3.0, flagged)

Goal: A working Metabase where we can connect a database, build a KPI question, see it on a dashboard and download CSV.

- path: `self-host-metabase/`
- keys: MB_PG_PASSWORD
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via self-host-docker · reliability 7/7
<!-- lp:generated:end -->
