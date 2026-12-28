import os, json, datetime

BASE = os.path.expanduser("~/vesper-hub")
STATE_FILE = os.path.join(BASE, "data", "state.json")
HEALTH_LOG = os.path.join(BASE, "data", "health.log")

SUB_PRICE = 9.99
REF_BONUS = 25.00
TARGET_REV = 500.00

if not os.path.exists(STATE_FILE):
    print("No state.json found yet. Run 'brain' first.")
    raise SystemExit(1)

with open(STATE_FILE, "r") as f:
    state = json.load(f)

deadline = datetime.date(2026, 12, 31)
days_left = max(0, (deadline - datetime.date.today()).days)

channels = state.get("channels", {})
ranked = []
total_clicks = 0
total_subs = 0

for ch, st in channels.items():
    cl = st.get("clicks", 0)
    sb = st.get("subs", 0)
    wt = st.get("weight", 1.0)
    conv = (sb / cl * 100) if cl > 0 else 0.0
    total_clicks += cl
    total_subs += sb
    ranked.append((ch, cl, sb, conv, wt))

ranked.sort(key=lambda x: x[4], reverse=True)
refs = state.get("referrals", 0)
est_rev = (total_subs * SUB_PRICE) + (refs * REF_BONUS)
pct = min(100, int((est_rev / TARGET_REV) * 100))
bar_fill = int(pct / 5)
bar = "█" * bar_fill + "░" * (20 - bar_fill)

print("\n" + "=" * 58)
print(f"  DEZREBEL GOD DASHBOARD  |  {days_left} DAYS TO DEC 31 CUTOFF")
print("=" * 58)
print(f"Total Clicks: {total_clicks}  |  Total Subs: {total_subs}  |  FV-1N4NQ2 Refs: {refs}")
print(f"Est. Sprint Value: ${est_rev:,.2f} / ${TARGET_REV:,.2f}  [{bar}] {pct}%")
print("-" * 58)
print(f"{'RANK':<6}{'CHANNEL':<12}{'CLICKS':<9}{'SUBS':<7}{'CONV%':<9}{'SCORE'}")
print("-" * 58)
for idx, (ch, cl, sb, conv, wt) in enumerate(ranked, 1):
    print(f"#{idx:<5}{ch.upper():<12}{cl:<9}{sb:<7}{conv:>5.1f}%   {wt}")
print("-" * 58)

print("\nRECENT WINS:")
for item in state.get("history", [])[-5:]:
    print(f"  [{item['time']}] {item['channel'].upper()}: {item['event']}")

if os.path.exists(HEALTH_LOG):
    with open(HEALTH_LOG, "r") as f:
        lines = f.readlines()
    if lines:
        print("\nLAST HEALTH CHECK:")
        print(" ", lines[-1].strip())
print("=" * 58 + "\n")
