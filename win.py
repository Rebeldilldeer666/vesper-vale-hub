import os, sys, json, subprocess, datetime

BASE = os.path.expanduser("~/vesper-hub")
STATE_FILE = os.path.join(BASE, "data", "state.json")
os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)

CHANNELS = ["tiktok", "instagram", "threads", "facebook"]

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "brand": "DezRebel Media",
        "persona": "Vesper Vale",
        "deadline": "2026-12-31",
        "referrals": 0,
        "channels": {c: {"clicks": 0, "subs": 0, "weight": 1.0} for c in CHANNELS},
        "history": []
    }

if len(sys.argv) < 3:
    print("Usage:")
    print("  win <channel> click [count]   (e.g., win tiktok click 5)")
    print("  win <channel> sub [count]     (e.g., win instagram sub)")
    print("  win <channel> ref [count]     (logs FV-1N4NQ2 creator signup)")
    print("Channels: tiktok, instagram, threads, facebook")
    sys.exit(1)

ch = sys.argv[1].lower()
action = sys.argv[2].lower()
qty = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 1

if ch not in CHANNELS:
    print(f"Unknown channel '{ch}'. Choose from: {', '.join(CHANNELS)}")
    sys.exit(1)

state = load_state()
state.setdefault("channels", {c: {"clicks": 0, "subs": 0, "weight": 1.0} for c in CHANNELS})
state["channels"].setdefault(ch, {"clicks": 0, "subs": 0, "weight": 1.0})
state.setdefault("referrals", 0)
state.setdefault("history", [])

if action in ("click", "clicks", "c"):
    state["channels"][ch]["clicks"] += qty
    label = f"+{qty} click(s)"
elif action in ("sub", "subs", "s"):
    state["channels"][ch]["subs"] += qty
    label = f"+{qty} subscriber(s)"
elif action in ("ref", "referral", "r"):
    state["referrals"] += qty
    state["channels"][ch]["subs"] += qty
    label = f"+{qty} creator referral(s) [FV-1N4NQ2]"
else:
    print("Action must be 'click', 'sub', or 'ref'.")
    sys.exit(1)

now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
state["history"].append({"time": now, "channel": ch, "event": label})
state["history"] = state["history"][-50:]

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

print(f"\n[WIN LOGGED] {ch.upper()} -> {label} @ {now}")
print("Triggering DezRebel Brain to re-rank landing page & push live...\n")
subprocess.run(["python", os.path.join(BASE, "dezrebel_brain.py")], check=False)
