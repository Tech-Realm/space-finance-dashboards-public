#!/usr/bin/env python3
"""Finance dashboards from a transactions CSV: monthly P&L, cash flow, burn and runway, unit economics, KPI HTML.
stdlib only. CSV columns: date (YYYY-MM-DD), amount (signed; + = money in), category, type (revenue|cogs|opex|capex|financing|tax)

usage: fin.py pnl FILE | cashflow FILE [--opening N] | runway FILE --cash N [--months 3] | unit FILE.json | html FILE --cash N --out F | selftest DIR
"""
import argparse, csv, html, json, os, sys
from collections import OrderedDict, defaultdict


def load(path):
    rows = []
    for r in csv.DictReader(open(path)):
        rows.append({"month": r["date"][:7], "amount": float(r["amount"]), "category": r["category"], "type": r["type"].strip().lower()})
    return rows


def pnl(rows):
    out = OrderedDict()
    for m in sorted({r["month"] for r in rows}):
        t = defaultdict(float)
        for r in rows:
            if r["month"] == m:
                t[r["type"]] += r["amount"]
        rev, cogs, opex, tax = t["revenue"], -t["cogs"], -t["opex"], -t["tax"]
        gp = rev - cogs
        out[m] = {"revenue": round(rev, 2), "cogs": round(cogs, 2), "gross_profit": round(gp, 2),
                  "gross_margin_pct": round(100 * gp / rev, 1) if rev else None, "opex": round(opex, 2),
                  "ebitda": round(gp - opex, 2), "net_income": round(gp - opex - tax, 2)}
    return out


def cashflow(rows, opening=0.0):
    out, bal = OrderedDict(), opening
    for m in sorted({r["month"] for r in rows}):
        op = sum(r["amount"] for r in rows if r["month"] == m and r["type"] in ("revenue", "cogs", "opex", "tax"))
        inv = sum(r["amount"] for r in rows if r["month"] == m and r["type"] == "capex")
        fin = sum(r["amount"] for r in rows if r["month"] == m and r["type"] == "financing")
        bal += op + inv + fin
        out[m] = {"operating": round(op, 2), "investing": round(inv, 2), "financing": round(fin, 2), "net": round(op + inv + fin, 2), "closing": round(bal, 2)}
    return out


def runway(rows, cash, months=3):
    """Net burn = average of the last N months' operating+investing outflow net of inflow (financing excluded)."""
    cf = cashflow(rows)
    last = list(cf.values())[-months:]
    burn = -sum(x["operating"] + x["investing"] for x in last) / len(last)
    gross = -sum(r["amount"] for r in rows if r["amount"] < 0 and r["type"] != "financing" and r["month"] in list(cf)[-months:]) / len(last)
    return {"cash": cash, "gross_burn": round(gross, 2), "net_burn": round(burn, 2),
            "runway_months": None if burn <= 0 else round(cash / burn, 1), "default_alive": burn <= 0}


def unit_economics(u):
    """u: {price, variable_costs:{name:amount}, cac, monthly_churn_pct, orders_per_month}"""
    vc = sum(u["variable_costs"].values())
    contrib = u["price"] - vc
    out = {"price": u["price"], "variable_cost": round(vc, 2), "contribution": round(contrib, 2),
           "contribution_margin_pct": round(100 * contrib / u["price"], 1) if u["price"] else None,
           "break_even_price": round(vc, 2)}
    if u.get("monthly_churn_pct"):
        life = 100 / u["monthly_churn_pct"]
        ltv = contrib * u.get("orders_per_month", 1) * life
        out.update(lifetime_months=round(life, 1), ltv=round(ltv, 2))
        if u.get("cac"):
            out.update(ltv_to_cac=round(ltv / u["cac"], 2), payback_months=round(u["cac"] / (contrib * u.get("orders_per_month", 1)), 1) if contrib > 0 else None)
    return out


def kpi_html(rows, cash):
    p, cf, rw = pnl(rows), cashflow(rows), runway(rows, cash)
    tr = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (m, v["revenue"], v["ebitda"], cf[m]["net"]) for m, v in p.items())
    tiles = "".join('<div class="tile"><b>%s</b><span>%s</span></div>' % (html.escape(k), html.escape(str(v))) for k, v in rw.items())
    return ("<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>KPIs</title>"
            "<style>body{font:15px system-ui;margin:24px;max-width:900px}.tiles{display:flex;flex-wrap:wrap;gap:12px}.tile{border:1px solid #ccc;border-radius:8px;padding:12px;min-width:140px}"
            ".tile b{display:block;font-size:12px;color:#555}table{border-collapse:collapse;margin-top:20px;width:100%%}td,th{border-bottom:1px solid #eee;padding:6px;text-align:right}td:first-child,th:first-child{text-align:left}</style>"
            "<h1>KPI dashboard</h1><div class=tiles>%s</div><table><tr><th>Month</th><th>Revenue</th><th>EBITDA</th><th>Net cash</th></tr>%s</table>" % (tiles, tr))


def selftest(fx):
    rows = load(os.path.join(fx, "transactions.csv"))
    p = pnl(rows)
    m = p["2026-10"]
    assert m["revenue"] == 12000 and m["cogs"] == 4000 and m["gross_profit"] == 8000 and m["opex"] == 9500 and m["ebitda"] == -1500, m
    cf = cashflow(rows, 50000)
    assert cf["2026-11"]["financing"] == 20000 and list(cf.values())[-1]["closing"] == round(50000 + sum(r["amount"] for r in rows), 2)
    rw = runway(rows, 60000)
    assert rw["net_burn"] > 0 and rw["runway_months"] == round(60000 / rw["net_burn"], 1), rw
    ue = unit_economics(json.load(open(os.path.join(fx, "unit.json"))))
    assert ue["contribution"] == 30 and ue["ltv_to_cac"] == 4.5, ue
    h = kpi_html(rows, 60000)
    assert "runway_months" in h and "2026-12" in h
    print(json.dumps({"pnl_2026-10": m, "runway": rw, "unit": ue}))
    print("RESULT OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd"); ap.add_argument("file", nargs="?")
    ap.add_argument("--opening", type=float, default=0); ap.add_argument("--cash", type=float, default=0)
    ap.add_argument("--months", type=int, default=3); ap.add_argument("--out")
    a = ap.parse_args()
    if a.cmd == "selftest":
        return selftest(a.file or "outcome/fixtures")
    if a.cmd == "unit":
        print(json.dumps(unit_economics(json.load(open(a.file))), indent=1)); return
    rows = load(a.file)
    if a.cmd == "pnl":
        print(json.dumps(pnl(rows), indent=1))
    elif a.cmd == "cashflow":
        print(json.dumps(cashflow(rows, a.opening), indent=1))
    elif a.cmd == "runway":
        print(json.dumps(runway(rows, a.cash, a.months), indent=1))
    elif a.cmd == "html":
        open(a.out, "w").write(kpi_html(rows, a.cash)); print("wrote", a.out)


if __name__ == "__main__":
    main()
