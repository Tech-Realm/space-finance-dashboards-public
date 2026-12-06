# self-host-metabase

Self-host Metabase OSS with a Postgres app DB behind localhost for KPI dashboards (AGPL-3.0, flagged)

## Goal
A working Metabase where we can connect a database, build a KPI question, see it on a dashboard and download CSV.

## Steps
1. `bash code/boot_check.sh`.
2. Add the data source (read-only DB user).
3. Create a question (e.g. revenue by month), add to a dashboard, download CSV.

## Edge cases
- Use a read-only DB user for data sources.
- AGPL: modifications served to others must be published; enterprise/ features are commercial.

## Don'ts
- Don't use :latest.
- Don't expose Postgres.
