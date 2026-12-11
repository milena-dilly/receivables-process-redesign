"""Builds the illustrative monthly metrics used by the dashboard.

Anchored on facts from the real case: ~30% of sales on unsecured credit before
the change, one R$25k default, a gradual ~12-month rollout, a few customers
lost and average revenue that did not fall. Everything else is illustrative.
"""
import json, math, random, csv, pathlib

random.seed(7)
ROOT = pathlib.Path(__file__).resolve().parents[1]
rows = []
for m in range(1, 25):
    phase = "Baseline" if m <= 6 else ("Rollout" if m <= 18 else "New process")
    season = 1 + 0.05 * math.sin((m - 2) / 12 * 2 * math.pi)
    revenue = round(250_000 * season * random.uniform(0.96, 1.04) * (1.0 if m <= 6 else (1.01 if m <= 18 else 1.03)), -2)
    if m <= 6:
        unsecured = random.uniform(0.29, 0.32)
    elif m <= 18:
        step = (m - 6) / 12
        unsecured = max(0.0, 0.30 * (1 - step) ** 1.15 + random.uniform(-0.01, 0.01))
    else:
        unsecured = 0.0
    if m == 18:
        unsecured = 0.0
    overdue = round((18_000 + 160_000 * unsecured + random.uniform(-4000, 4000)), -2)
    writeoff = 25_000 if m == 4 else round(max(0, random.uniform(800, 3500) * unsecured / 0.3), -2)
    if m > 18:
        writeoff = 0
    accounts = 148 - round(8 * min(1, max(0, (m - 6) / 12)))
    dso = round(52 - 25 * min(1, max(0, (m - 6) / 12)) + random.uniform(-1.5, 1.5), 1)
    adoption = 0 if m <= 6 else (100 if m > 18 else round(min(100, 15 + (m - 7) * 8 + random.uniform(-3, 3))))
    rows.append(dict(month=m, label=f"M{m}", phase=phase, revenue=revenue,
                     unsecured_share=round(unsecured * 100, 1), overdue_balance=overdue,
                     bad_debt=writeoff, active_accounts=accounts, dso_days=dso,
                     policy_adoption=adoption))

base = [r for r in rows if r["phase"] == "Baseline"]
after = [r for r in rows if r["phase"] == "New process"]
avg = lambda rs, k: sum(r[k] for r in rs) / len(rs)
summary = dict(
    unsecured_before=round(avg(base, "unsecured_share"), 1), unsecured_after=0.0,
    largest_default_before=25_000, largest_default_after=0,
    revenue_before=round(avg(base, "revenue")), revenue_after=round(avg(after, "revenue")),
    dso_before=round(avg(base, "dso_days")), dso_after=round(avg(after, "dso_days")),
    accounts_before=base[0]["active_accounts"], accounts_after=after[-1]["active_accounts"],
    rollout_months=12,
)
summary["revenue_change_pct"] = round((summary["revenue_after"] / summary["revenue_before"] - 1) * 100, 1)
summary["accounts_retained_pct"] = round(summary["accounts_after"] / summary["accounts_before"] * 100)
funnel = [
    {"step": "D+1 · Automatic reminder", "share": 58},
    {"step": "D+10 · Phone call", "share": 24},
    {"step": "D+20 · Formal notice", "share": 12},
    {"step": "D+30 · Extrajudicial notice", "share": 5},
    {"step": "Unresolved · Legal action", "share": 1},
]
out = dict(monthly=rows, summary=summary, funnel=funnel)
(ROOT / "data" / "illustrative_metrics.json").write_text(json.dumps(out, indent=1))
with open(ROOT / "data" / "illustrative_metrics.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print(json.dumps(summary, indent=1))
