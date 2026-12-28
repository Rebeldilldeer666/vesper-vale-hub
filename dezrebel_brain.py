import os, re, json, subprocess, datetime, urllib.request

BASE = os.path.expanduser("~/vesper-hub")
DATA = os.path.join(BASE, "data")
os.makedirs(DATA, exist_ok=True)

STATE_FILE = os.path.join(DATA, "state.json")
TRENDS_FILE = os.path.join(DATA, "trends.json")
HEALTH_LOG = os.path.join(DATA, "health.log")
NOW = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

CHANNELS = ["tiktok", "instagram", "threads", "facebook"]

default_state = {
    "brand": "DezRebel Media",
    "persona": "Vesper Vale",
    "deadline": "2026-12-31",
    "referrals": 0,
    "channels": {c: {"clicks": 0, "subs": 0, "weight": 1.0} for c in CHANNELS},
    "history": []
}

state = default_state.copy()
if os.path.exists(STATE_FILE):
    try:
        with open(STATE_FILE, "r") as f:
            loaded = json.load(f)
        if isinstance(loaded, dict):
            state.update(loaded)
    except Exception:
        pass

state.setdefault("channels", {})
for c in CHANNELS:
    state["channels"].setdefault(c, {"clicks": 0, "subs": 0, "weight": 1.0})
state.setdefault("referrals", 0)
state.setdefault("history", [])

# Live Trend Radar (Google Trends US RSS + Reddit AI Art)
tags = ["#aigirl", "#virtualmodel", "#aiinfluencer", "#digitalmuse", "#vespervale", "#dezrebel"]
hooks = []

try:
    req = urllib.request.Request(
        "https://google.com",
        headers={"User-Agent": "DezRebelOmega/4.0"}
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        xml = resp.read().decode("utf-8", errors="ignore")
        titles = re.findall(r"<title>(.*?)</title>", xml)[1:6]
        hooks.extend([f"Breakout Trend: {t.strip()[:45]}" for t in titles if t.strip()])
except Exception:
    pass

try:
    req = urllib.request.Request(
        "https://reddit.com",
        headers={"User-Agent": "DezRebelOmega/4.0"}
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        raw = json.loads(resp.read().decode())
        hooks.extend([p["data"]["title"][:55] for p in raw.get("data", {}).get("children", [])])
except Exception:
    pass

if not hooks:
    hooks = ["Late night cyber aesthetic", "Digital muse behind the scenes", "AI creator workflow"]

with open(TRENDS_FILE, "w") as f:
    json.dump({"updated": NOW, "tags": tags, "hooks": hooks}, f, indent=2)

# Re-rank Traffic Channels by Weighted ROI
ranked = []
for ch in CHANNELS:
    st = state["channels"][ch]
    cl = int(st.get("clicks", 0))
    sb = int(st.get("subs", 0))
    score = round((sb * 15) + cl + 1.0, 2)
    st["weight"] = score
    ranked.append((ch, cl, sb, score))

ranked.sort(key=lambda x: x[3], reverse=True)
top_ch = ranked[0][0]

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

# Generate Daily Play Pack
vip_utm = f"https://fanvue.com{top_ch}&utm_medium=dm"
ref_url = "https://fanvue.com/signup?referral=FV-1N4NQ2"

daily_pack = f"""=== DEZREBEL OMEGA DAILY PLAY ({NOW}) ===
TOP TRAFFIC CHANNEL: {top_ch.upper()} (Focus 60% of today's output here)
DEADLINE: Dec 31, 2026 (Push VIP subs & FV-1N4NQ2 creator signups)

[1] SHORT-FORM VIDEO HOOKS
- Hook A: "Zero studio. Built on a phone. Watch what Vesper Vale just unlocked."
- Hook B: "POV: You unlocked Vesper Vale's private vault before the Dec 31 cutoff."
- Hook C: "Everyone is sleeping on AI creators right now. Link in bio to see why."
Tags: {" ".join(tags)}

[2] DM CLOSER SCRIPTS
- Fan Closer: "Hey! Glad you stopped by 👀 My uncensored vault & custom sets live on Fanvue right now -> {vip_utm}"
- Creator Ref: "Want to launch your own AI persona before Dec 31? Use my fast-track code FV-1N4NQ2 -> {ref_url}"
"""

with open(os.path.join(BASE, "daily_pack.txt"), "w") as f:
    f.write(daily_pack)

# Generate High-Converting Landing Page with QR + One-Tap Share
hub_vip = f"https://fanvue.com{top_ch}"
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Vesper Vale | DezRebel Hub</title>
<style>
  body {{ background:#09090b; color:#f4f4f5; font-family:system-ui,-apple-system,sans-serif; text-align:center; padding:24px 14px; margin:0; }}
  .card {{ max-width:440px; margin:0 auto; background:#18181b; border:1px solid #27272a; border-radius:18px; padding:24px 18px; box-shadow:0 10px 30px rgba(225,29,72,0.18); }}
  .badge {{ display:inline-block; background:#e11d4822; color:#fb7185; border:1px solid #e11d4855; font-size:0.75rem; font-weight:700; padding:4px 10px; border-radius:999px; margin-bottom:10px; }}
  h1 {{ font-size:1.75rem; margin:0 0 4px; }}
  p {{ color:#a1a1aa; font-size:0.92rem; margin:0 0 18px; }}
  a.btn, button.btn {{ display:block; width:100%; box-sizing:border-box; background:#e11d48; color:#fff; text-decoration:none; font-weight:700; font-size:1rem; padding:14px; border-radius:12px; margin:10px 0; border:none; cursor:pointer; }}
  a.btn.alt, button.btn.alt {{ background:#27272a; border:1px solid #3f3f46; }}
  .qr-box {{ margin:18px auto 8px; padding:12px; background:#fff; border-radius:12px; width:148px; height:148px; }}
  .qr-box img {{ width:100%; height:100%; display:block; }}
  .foot {{ font-size:0.75rem; color:#71717a; margin-top:16px; }}
</style>
</head>
<body>
  <div class="card">
    <div class="badge">FOUNDING VIP VAULT &bull; DEC 31 CUTOFF</div>
    <h1>Vesper Vale</h1>
    <p>Official Hub &bull; Powered by DezRebel Media</p>
    <a class="btn" href="{hub_vip}">Enter Vesper's VIP Fanvue</a>
    <a class="btn alt" href="https://beacons.ai/dezrebel">All Links &amp; Socials (Beacons)</a>
    <a class="btn alt" href="{ref_url}">Launch Your AI Creator Page (Code: FV-1N4NQ2)</a>
    <button class="btn alt" onclick="navigator.clipboard.writeText(window.location.href);this.innerText='Hub Link Copied!'">Copy &amp; Share Hub Link</button>
    <div class="qr-box">
      <img src="https://qrserver.com" alt="Scan Vesper Vale Hub QR">
    </div>
    <div class="foot">Auto-synced by DezRebel Omega &bull; {NOW}</div>
  </div>
</body>
</html>"""

with open(os.path.join(BASE, "index.html"), "w") as f:
    f.write(html)

# Self-Audit & Git Sync
checks = {
    "git_repo": os.path.isdir(os.path.join(BASE, ".git")),
    "state_json": os.path.exists(STATE_FILE),
    "daily_pack": os.path.exists(os.path.join(BASE, "daily_pack.txt")),
    "index_html": os.path.exists(os.path.join(BASE, "index.html"))
}

git_status = "Skipped (no git repo)"
if checks["git_repo"]:
    try:
        subprocess.run(["git", "config", "pull.rebase", "true"], cwd=BASE, check=False)
        subprocess.run(["git", "add", "index.html", "daily_pack.txt", "data/state.json", "data/trends.json", "data/health.log"], cwd=BASE, check=False)
        subprocess.run(["git", "commit", "-m", f"DezRebel Omega sync {NOW}"], cwd=BASE, check=False)
        subprocess.run(["git", "pull", "-X", "ours"], cwd=BASE, check=False)
        subprocess.run(["git", "push"], cwd=BASE, check=True)
        git_status = "Pushed live to GitHub Pages"
    except Exception as e:
        git_status = f"Git note: {e}"

with open(HEALTH_LOG, "a") as f:
    f.write(f"[{NOW}] Checks={checks} | Git={git_status} | Top={top_ch}\n")

print(f"[OMEGA BRAIN SYNCED] Top={top_ch.upper()} | Git={git_status}")
