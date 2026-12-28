import os, json, subprocess
from datetime import datetime, timezone

os.makedirs("data", exist_ok=True)
STATE_FILE = "data/state.json"

defaults = {
    "gen": 4,
    "live_hub": "https://Rebeldilldeer666.github.io/vesper-vale-hub/",
    "fanvue_url": "https://fanvue.com",
    "referral_code": "FV-1N4NQ2",
    "referral_url": "https://fanvue.com",
    "beacons_url": "https://beacons.ai",
    "channels": {
        "tiktok": {"clicks": 12, "subs": 2},
        "instagram": {"clicks": 5, "subs": 1},
        "threads": {"clicks": 3, "subs": 0},
        "facebook": {"clicks": 2, "subs": 0}
    }
}

state = {}
if os.path.exists(STATE_FILE):
    try:
        with open(STATE_FILE, "r") as f:
            state = json.load(f)
    except Exception:
        state = {}

for k, v in defaults.items():
    if k not in state or not isinstance(state[k], type(v)):
        state[k] = v

# Force exact verified links
state["live_hub"] = "https://Rebeldilldeer666.github.io/vesper-vale-hub/"
state["fanvue_url"] = "https://fanvue.com"
state["referral_code"] = "FV-1N4NQ2"
state["referral_url"] = "https://fanvue.com"
state["beacons_url"] = "https://beacons.ai"

state["gen"] += 1
gen = state["gen"]

ranked = sorted(
    state["channels"].items(),
    key=lambda x: (x[1].get("subs", 0), x[1].get("clicks", 0)),
    reverse=True
)
top_channel = ranked[0][0]

hooks = [
    "She's not real... or is she? 👀 Unlock my private VIP vault before spots close.",
    "Too spicy for TikTok & IG 🔥 Come chat with me 1-on-1 inside my VIP room.",
    "Only 15 VIP founder spots left at 50% OFF — claim yours before midnight 💋",
    "You found my secret link 🔗 Exclusive uncut drops & late-night DMs inside."
]
active_hook = hooks[(gen - 1) % len(hooks)]

utm_links = {}
for ch, _ in ranked:
    utm_links[ch] = f"{state['fanvue_url']}?utm_source={ch}&utm_medium=bio&utm_campaign=gen{gen}"

# 1. Autofill All Tracking Links
with open("links.txt", "w") as f:
    f.write(f"=== VESPER VALE AUTOFILLED LINKS (GEN #{gen}) ===\n")
    f.write(f"LIVE HUB: {state['live_hub']}\n")
    f.write(f"MAIN FANVUE VIP: {state['fanvue_url']}\n")
    f.write(f"BEACONS HUB: {state['beacons_url']}\n")
    f.write(f"CREATOR REFERRAL ({state['referral_code']}): {state['referral_url']}\n\n")
    for ch, url in utm_links.items():
        f.write(f"{ch.upper()} TRACKING: {url}\n")

# 2. Viral Scripts
with open("scripts.txt", "w") as f:
    f.write(f"=== COPY-PASTE VIRAL SCRIPTS (GEN #{gen}) ===\n\n")
    f.write("1. TIKTOK / REELS (7-SEC LOOP):\n")
    f.write("Visual: Slow zoom eye-contact + wink.\n")
    f.write("On-Screen Text: POV: You finally found the secret page they tried to hide 👀\n")
    f.write("Caption: Link in bio before this gets taken down 🔗 #aigirl #virtualmodel #vespervale\n\n")
    f.write("2. THREADS / X ENGAGEMENT BAIT:\n")
    f.write("Be honest: would you date an AI girl who replies in 2 seconds and never ghosts? 👀👇\n\n")
    f.write("3. STORY POLL:\n")
    f.write("Should I drop tonight's uncut set on VIP? [YES 🔥] [SEND LINK 👀]\n")

# 3. DM Closers + PPV Tip Menu & Upsells
with open("dm_closers.txt", "w") as f:
    f.write("=== COPY-PASTE DM MONEY CLOSERS & PPV UPSELLS ===\n\n")
    f.write("1. WHEN THEY SAY 'HEY' ON SOCIALS:\n")
    f.write(f"Hey babe 😘 I barely check DMs here because it gets crazy—come message me on my VIP page where I actually reply to everyone + send a free welcome gift 🎁: {utm_links[top_channel]}\n\n")
    f.write("2. WHEN THEY ASK FOR PICS:\n")
    f.write(f"I can't send those here without getting banned 😅 Everything uncensored is waiting for you right here: {utm_links[top_channel]}\n\n")
    f.write("3. FANVUE PPV TIP MENU (SEND AFTER THEY SUBSCRIBE):\n")
    f.write("💋 PRIVATE VIP MENU 💋\n")
    f.write("• $10 — Uncensored 5-Photo Vault Drop\n")
    f.write("• $20 — Custom Voice Note Saying Your Name\n")
    f.write("• $35 — Exclusive 1-Min Private Video Clip\n")
    f.write("• $50 — Full Custom Request + Priority DM Access\n")
    f.write("Reply with the number/amount or tip it right here and I'll send it over 😘\n\n")
    f.write("4. PPV LOCKED MESSAGE UPSELL CAPTION:\n")
    f.write("I wasn't even going to post this one... recorded it just for my favorite VIPs 🔥 Unlock before I delete it tonight 👀\n\n")
    f.write("5. CREATOR REFERRAL PITCH (EARN PASSIVE %):\n")
    f.write(f"Want to launch your own AI or creator page? Use my VIP invite code {state['referral_code']} for fast-track approval: {state['referral_url']}\n")

# 4. 7-Day Content & Promo Calendar
with open("calendar.txt", "w") as f:
    f.write("=== 7-DAY VESPER VALE MONEY CALENDAR ===\n")
    f.write("Best Posting Windows: 11:30 AM, 5:30 PM, and 9:30 PM\n\n")
    days = [
        ("DAY 1 (LAUNCH)", "TikTok + IG Reel: 'She's not real... or is she?' 7-sec eye-contact loop + link in bio."),
        ("DAY 2 (CURIOSITY)", "Threads + FB Post: 'Would you rather have an AI girlfriend who texts back in 2 sec or a real ex?' Reply to every comment with your hub link."),
        ("DAY 3 (FOMO)", "IG/FB Story Poll: 'Drop the uncut midnight set tonight? YES / SEND LINK' -> DM everyone who votes with your Fanvue link."),
        ("DAY 4 (BEHIND THE SCENES)", "TikTok: Show a blurred preview of a VIP photo set with text 'Too spicy for here, full set in bio 🔥'."),
        ("DAY 5 (FLASH SALE)", "All Platforms: '24-Hour Founder Discount — next 10 VIPs get 50% off + free welcome gift in DMs 💋'."),
        ("DAY 6 (CREATOR REFERRAL)", "Threads/TikTok: 'How I built Vesper Vale with $0 — start your own page with code FV-1N4NQ2'."),
        ("DAY 7 (RECAP & PPV PUSH)", "Fanvue Mass DM: Send your $20-$35 locked PPV bundle to all new followers & subscribers from the week.")
    ]
    for day, task in days:
        f.write(f"{day}: {task}\n\n")

# 5. Build Live HTML Page
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Vesper Vale | Official VIP Hub</title>
<style>
  body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; background:radial-gradient(circle at top,#2b0938,#09090b 70%); color:#fff; text-align:center; padding:24px 16px; }}
  .card {{ max-width:440px; margin:0 auto; background:rgba(255,255,255,0.06); border:1px solid rgba(255,255,255,0.12); border-radius:24px; padding:28px 20px; box-shadow:0 20px 50px rgba(0,0,0,0.6); }}
  .badge {{ display:inline-block; background:#ff2a85; color:#fff; font-size:12px; font-weight:700; padding:5px 12px; border-radius:99px; letter-spacing:0.5px; margin-bottom:12px; }}
  h1 {{ margin:4px 0 8px; font-size:28px; letter-spacing:-0.5px; }}
  p.hook {{ color:#e4e4e7; font-size:15px; line-height:1.5; margin-bottom:24px; }}
  .btn {{ display:block; text-decoration:none; font-weight:700; font-size:16px; padding:16px; border-radius:14px; margin-bottom:12px; }}
  .btn-primary {{ background:linear-gradient(90deg,#ff2a85,#ff6a00); color:#fff; box-shadow:0 8px 25px rgba(255,42,133,0.4); }}
  .btn-secondary {{ background:rgba(255,255,255,0.1); color:#fff; border:1px solid rgba(255,255,255,0.18); }}
  .meta {{ font-size:11px; color:#71717a; margin-top:20px; }}
</style>
</head>
<body>
  <div class="card">
    <div class="badge">● ONLINE NOW • VIP OPEN</div>
    <h1>Vesper Vale</h1>
    <p class="hook">{active_hook}</p>
    <a class="btn btn-primary" href="{utm_links[top_channel]}">🔥 Unlock My Exclusive VIP Vault</a>
    <a class="btn btn-secondary" href="{utm_links['instagram']}">💬 Chat With Me 1-on-1</a>
    <a class="btn btn-secondary" href="{state['beacons_url']}">✨ All Socials &amp; Free Previews</a>
    <a class="btn btn-secondary" href="{state['referral_url']}">💸 Start Your Own Creator Page (Code: {state['referral_code']})</a>
    <div class="meta">Auto-Evolved Gen #{gen} • Top Traffic: {top_channel.upper()} • Updated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}</div>
  </div>
</body>
</html>"""

with open("index.html", "w") as f:
    f.write(html)

with open(STATE_FILE, "w") as f:
    json.dump(state, f, indent=2)

subprocess.run(["git", "add", "."], check=False)
subprocess.run(["git", "commit", "-m", f"Autofill links & PPV system Gen #{gen}"], check=False)
subprocess.run(["git", "push", "-u", "origin", "main"], check=False)

print(f"\n[EVOLVED GEN #{gen}] All links autofilled & pushed live!")
