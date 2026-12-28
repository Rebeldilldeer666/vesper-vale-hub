import os, json, datetime
BASE = os.path.expanduser("~/vesper-hub")
STATE_FILE = os.path.join(BASE, "data", "state.json")
HEALTH_LOG = os.path.join(BASE, "data", "health.log")
with open(STATE_FILE, "r") as f:
state = json.load(f)
days_left = max(0, (datetime.date(2026, 12, 31) - datetime.date.today()).days)
ranked = []
total_clicks, total_subs = 0, 0
for ch, st in state.get("channels", {}).items():
cl, sb, wt = st.get("clicks", 0), st.get("subs", 0), st.get("weight", 1.0)
conv = (sb / cl * 100) if cl > 0 else 0.0
total_clicks += cl
total_subs += sb
ranked.append((ch, cl, sb, conv, wt))
ranked.sort(key=lambda x: x[4], reverse=True)
refs = state.get("referrals", 0)
est_rev = (total_subs * 9.99) + (refs * 25.00)
pct = min(100, int((est_rev / 500.00) * 100))
bar = "█" * int(pct / 5) + "░" * (20 - int(pct / 5))
print("\n" + "=" * 58)
print(f"  DEZREBEL GOD DASHBOARD  |  {days_left} DAYS TO DEC 31 CUTOFF")
print("=" * 58)
print(f"Clicks: {total_clicks}  |  Subs: {total_subs}  |  FV-1N4NQ2 Refs: {refs}")
print(f"Sprint Goal: ${est_rev:,.2f} / $500.00  [{bar}] {pct}%")
print("-" * 58)
print(f"{'RANK':<6}{'CHANNEL':<12}{'CLICKS':<9}{'SUBS':<7}{'CONV%':<9}{'SCORE'}")
print("-" * 58)
for idx, (ch, cl, sb, conv, wt) in enumerate(ranked, 1):
print(f"#{idx:<5}{ch.upper():<12}{cl:<9}{sb:<7}{conv:>5.1f}%   {wt}")
print("=" * 58 + "\n")
