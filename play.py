import os, json, datetime, subprocess

BASE = os.path.expanduser("~/vesper-hub")
STATE_FILE = os.path.join(BASE, "data", "state.json")
TRENDS_FILE = os.path.join(BASE, "data", "trends.json")
PACK_FILE = os.path.join(BASE, "daily_pack.txt")

if not os.path.exists(STATE_FILE):
    subprocess.run(["python", os.path.join(BASE, "dezrebel_brain.py")], check=False)

with open(STATE_FILE, "r") as f:
    state = json.load(f)

channels = state.get("channels", {})
ranked = sorted(channels.items(), key=lambda x: x[1].get("weight", 1.0), reverse=True)
top_ch = ranked[0][0] if ranked else "tiktok"

tags = ["#aigirl", "#virtualmodel", "#aiinfluencer", "#digitalmuse", "#vespervale", "#dezrebel"]
if os.path.exists(TRENDS_FILE):
    try:
        with open(TRENDS_FILE, "r") as f:
            tags = json.load(f).get("tags", tags)
    except Exception:
        pass

deadline = datetime.date(2026, 12, 31)
days_left = max(0, (deadline - datetime.date.today()).days)
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

hub_utm = f"https://github.io/vesper-vale-hub/?utm_source={top_ch}&utm_medium=bio"
fanvue_utm = f"https://fanvue.com{top_ch}&utm_medium=direct"
ref_link = "https://fanvue.com/signup?referral=FV-1N4NQ2"

print("\n" + "█" * 58)
print(f"  DEZREBEL GOD MODE  //  BATTLE STATIONS ({now})")
print(f"  PRIMARY STRIKE VECTOR: {top_ch.upper()}  |  CUTOFF: {days_left} DAYS LEFT")
print("█" * 58)

print("\n[1] BIO & PINNED LINK ARSENAL (COPY & PASTE)")
print(f"  Bio Line:   Vesper Vale // Digital Muse ⚡ Powered by @DezRebel")
print(f"  Bio Link:   {hub_utm}")
print(f"  Pinned Msg: VIP vault + exclusive drops live before Dec 31 -> {fanvue_utm}")

print("\n[2] 3 RAPID-FIRE VIDEO HOOKS (POST TO " + top_ch.upper() + " FIRST)")
print("  • Hook 1: \"Zero studio. Built on a phone. Watch what Vesper Vale just unlocked.\"")
print("  • Hook 2: \"POV: You caught Vesper's private vault before the Dec 31 lock.\"")
print("  • Hook 3: \"Everyone is sleeping on AI creators right now. Link in bio to see why.\"")
print(f"  • Hashtags: {' '.join(tags)}")

print("\n[3] DM CLOSER AMMO (INSTANT REPLY TEMPLATES)")
print(f"  • Fan Closer:  \"Hey! Glad you stopped by 👀 My uncensored vault & custom drops are right here -> {fanvue_utm}\"")
print(f"  • Creator Ref: \"Want to launch your own AI model before the Dec 31 ID cutoff? Use my fast-track code FV-1N4NQ2 -> {ref_link}\"")

print("\n[4] AI VISUAL GENERATION PROMPTS (MIDJOURNEY / FLUX / KLING)")
print("  • Prompt A: \"Editorial night portrait of Vesper Vale, cyber-noir neon crimson and electric blue rim light, fitted black leather jacket, intense eye contact, 85mm f/1.4, hyper-realistic, 8k\"")
print("  • Prompt B: \"Candid late-night bedroom studio vibe, warm golden lamp glow, messy dark waves, soft film grain, natural skin texture, shallow depth of field, cinematic\"")

print("\n[5] QUICK-LOG COMMANDS (RUN AFTER POSTING)")
print(f"  • Log clicks:  win {top_ch} click 10")
print(f"  • Log sub:     win {top_ch} sub")
print(f"  • Log creator: win {top_ch} ref")
print(f"  • Full stats:  god")
print("█" * 58 + "\n")
