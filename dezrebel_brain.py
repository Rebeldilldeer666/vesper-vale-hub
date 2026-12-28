import re
import os, json, subprocess, datetime, urllib.request

BASE = os.path.expanduser("~/vesper-hub")
DATA = os.path.join(BASE, "data")
os.makedirs(DATA, exist_ok=True)

STATE_FILE = os.path.join(DATA, "state.json")
TRENDS_FILE = os.path.join(DATA, "trends.json")
HEALTH_LOG = os.path.join(DATA, "health.log")

NOW = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# 1. LOAD OR INITIALIZE STATE & TRAFFIC RANKINGS
default_state = {
    "brand": "DezRebel Media",
    "persona": "Vesper Vale",
    "deadline": "2026-12-31",
    "links": {
        "fanvue": "https://www.fanvue.com/vesper_vail",
        "beacons": "https://beacons.ai/dezrebel",
        "referral": "https://fanvue.com/signup?referral=FV-1N4NQ2",
        "hub": "https://rebeldilldeer666.github.io/vesper-vale-hub/"
    },
    "channels": {
        "tiktok": {"clicks": 0, "subs": 0, "weight": 1.0},
        "instagram": {"clicks": 0, "subs": 0, "weight": 1.0},
        "threads": {"clicks": 0, "subs": 0, "weight": 1.0},
        "facebook": {"clicks": 0, "subs": 0, "weight": 1.0}
    }
}

if os.path.exists(STATE_FILE):
    try:
        with open(STATE_FILE, "r") as f:
            state = json.load(f)
    except Exception:
        state = default_state
else:
    state = default_state

for k, v in default_state.items():
    if k not in state:
        state[k] = v

# 2. CRAWL LIVE TRENDS (REDDIT + GOOGLE TRENDS RSS FALLBACK)
tags = ["#aigirl", "#virtualmodel", "#aiinfluencer", "#digitalmuse", "#vespervale", "#dezrebel"]
posts = []
try:
    req = urllib.request.Request(
        "https://google.com",
        headers={"User-Agent": "DezRebelBrain/3.0"}
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        xml = resp.read().decode("utf-8", errors="ignore")
        titles = re.findall(r"<title>(.*?)</title>", xml)[1:6]
        posts.extend([f"Trend: {t[:45]}" for t in titles if t])
except Exception:
    pass

try:
    req = urllib.request.Request(
        "https://reddit.com",
        headers={"User-Agent": "DezRebelBrain/3.0"}
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        raw = json.loads(resp.read().decode())
        posts.extend([p["data"]["title"][:55] for p in raw.get("data", {}).get("children", [])])
except Exception:
    pass

if not posts:
    posts = ["Late night cyber aesthetic", "Digital muse behind the scenes", "AI creator workflow"]

with open(TRENDS_FILE, "w") as f:
    json.dump({"updated": NOW, "tags": tags, "hooks": posts}, f, indent=2)

# 3. RE-RANK TRAFFIC CHANNELS BY ROI SCORE
ranked = []
for ch, stats in state["channels"].items():
    score = (stats.get("subs", 0) * 15) + (stats.get("clicks", 0) * 1) + 1
    stats["weight"] = round(score, 2)
    ranked.append((ch, stats["clicks"], stats["subs"], stats["weight"]))

ranked.sort(key=lambda x: x[3], reverse=True)
top_channel = ranked[0][0]

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

# 4. GENERATE TODAY'S DEZREBEL + VESPER VALE CONTENT PACK
daily_pack = f"""=== DEZREBEL BRAIN DAILY PLAY ({NOW}) ===
TOP TRAFFIC CHANNEL: {top_channel.upper()} (Focus 60% of today's posts here)
ID VERIFICATION DEADLINE: Dec 31 (Priority: Push FV-1N4NQ2 creator signups & Fanvue subs)

[1] SHORT-FORM VIDEO HOOKS (TikTok / Reels / Shorts)
- Hook A: "They told me a digital muse couldn't outperform a real studio... watch this."
- Hook B: "POV: You unlocked Vesper Vale's private vault before the Dec 31 cutoff."
- Hook C: "Built on a phone. Powered by DezRebel Brain. Link in bio."
Trending Tags: {" ".join(tags)}

[2] DM CLOSER SCRIPTS (Copy & Paste)
- Warm Lead: "Hey! Glad you found Vesper 👀 My exclusive drops & custom sets live on Fanvue right now -> https://fanvue.com{top_channel}&utm_medium=dm"
- Creator Referral Pitch: "Want to launch your own AI persona before Dec 31? Use my creator fast-track code FV-1N4NQ2 here -> https://fanvue.com/signup?referral=FV-1N4NQ2"

[3] IMAGE / VIDEO GENERATION PROMPTS
- Prompt 1: "Ultra-detailed editorial portrait of Vesper Vale, moody neon magenta and cyan rim lighting, leather jacket, confident gaze, 85mm lens, photorealistic, 8k"
- Prompt 2: "Cozy late-night studio setup, warm amber glow, candid over-the-shoulder look, cinematic film grain, shallow depth of field"
"""

with open(os.path.join(BASE, "daily_pack.txt"), "w") as f:
    f.write(daily_pack)

# 5. UPGRADE LANDING PAGE (index.html) WITH TOP CHANNEL ROUTING
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Vesper Vale | DezRebel Hub</title>
<style>
  body {{ background:#09090b; color:#f4f4f5; font-family:system-ui,sans-serif; text-align:center; padding:32px 16px; }}
  .card {{ max-width:440px; margin:0 auto; background:#18181b; border:1px solid #27272a; border-radius:16px; padding:24px; }}
  h1 {{ font-size:1.6rem; margin-bottom:4px; }}
  p {{ color:#a1a1aa; font-size:0.95rem; margin-bottom:20px; }}
  a.btn {{ display:block; background:#e11d48; color:#fff; text-decoration:none; font-weight:700; padding:14px; border-radius:10px; margin:12px 0; }}
  a.btn.alt {{ background:#27272a; border:1px solid #3f3f46; }}
  .foot {{ font-size:0.75rem; color:#71717a; margin-top:20px; }}
</style>
</head>
<body>
  <div class="card">
    <h1>Vesper Vale</h1>
    <p>Official Hub &bull; Powered by DezRebel Media</p>
    <a class="btn" href="https://fanvue.com{top_channel}">Enter Vesper's VIP Fanvue</a>
    <a class="btn alt" href="https://beacons.ai/dezrebel">All Links &amp; Socials (Beacons)</a>
    <a class="btn alt" href="https://fanvue.com/signup?referral=FV-1N4NQ2">Launch Your AI Creator Page (Code: FV-1N4NQ2)</a>
    <div style="margin:18px 0;padding:14px;background:#09090b;border:1px solid #27272a;border-radius:12px;">
      <img src="https://qrserver.com" alt="Vesper Vale QR" style="border-radius:8px;margin-bottom:8px;">
      <div style="font-size:0.8rem;color:#a1a1aa;">Scan or tap below to share Vesper Vale</div>
      <button onclick="navigator.clipboard.writeText(window.location.href);this.innerText='Link Copied!';" style="margin-top:8px;background:#e11d48;color:#fff;border:none;padding:8px 16px;border-radius:8px;font-weight:700;cursor:pointer;">Copy Hub Link</button>
    </div>
    <div class="foot">Auto-synced by DezRebel Brain &bull; {NOW}</div>
  </div>
</body>
</html>"""

with open(os.path.join(BASE, "index.html"), "w") as f:
    f.write(html)

# 6. HEALTH CHECK & GIT AUTO-PUSH
checks = {
    "git_repo": os.path.isdir(os.path.join(BASE, ".git")),
    "state_json": os.path.exists(STATE_FILE),
    "daily_pack": os.path.exists(os.path.join(BASE, "daily_pack.txt")),
    "index_html": os.path.exists(os.path.join(BASE, "index.html"))
}

git_status = "Skipped (no git repo)"
if checks["git_repo"]:
    try:
        subprocess.run(["git", "add", "."], cwd=BASE, check=True)
        subprocess.run(["git", "commit", "-m", f"DezRebel Brain sync {NOW}"], cwd=BASE, check=False)
        subprocess.run(["git", "push"], cwd=BASE, check=True)
        git_status = "Pushed live to GitHub Pages"
    except Exception as e:
        git_status = f"Git warning: {e}"

with open(HEALTH_LOG, "a") as f:
    f.write(f"[{NOW}] Checks={checks} | Git={git_status} | Top={top_channel}\n")

print("\n=== DEZREBEL BRAIN REPORT ===")
print("Health Checks:", checks)
print("GitHub Sync:  ", git_status)
print("\n=== TRAFFIC RANKINGS ===")
for idx, (ch, cl, sb, wt) in enumerate(ranked, 1):
    print(f"#{idx} {ch.upper():<10} | Clicks: {cl:<4} | Subs: {sb:<3} | Score: {wt}")
print("\n=== TODAY'S PACK SAVED TO ~/vesper-hub/daily_pack.txt ===")
print(daily_pack)
