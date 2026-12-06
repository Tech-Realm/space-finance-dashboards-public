# publish-a-kpi-dashboard

Publish a KPI dashboard (runway tiles + monthly revenue/EBITDA/net cash table) as one static, responsive HTML page

## Goal
The owner or a client opens one page and sees runway and monthly KPIs, self-hosted.

## Steps
2. Bigger needs: Evidence.dev (MIT, SQL+markdown -> static site), Superset (Apache-2.0), Grafana (AGPL, flagged) or Metabase (AGPL, flagged).

## Edge cases
- Large files: aggregate first.
- Mobile: tiles wrap; table scrolls.

## Don'ts
- Don't publish to third-party hosts.
