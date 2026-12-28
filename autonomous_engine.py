import os, json, subprocess
from datetime import datetime, timezone

STATE_FILE = "data/state.json"
with open(STATE_FILE, "r") as f:
    state = json.load(f)

gen = state.get("gen", 1)
day_index = datetime.now(timezone.utc).weekday()

themes = [
    ("MIDNIGHT CYBERPUNK", "dimly lit luxury cyberpunk loft, neon magenta and cyan reflections, sleek black bodysuit, glowing city skyline through floor-to-ceiling windows"),
    ("COZY MORNING GFE", "warm golden hour sunlight through sheer white curtains, oversized off-shoulder cashmere sweater, holding ceramic mug on a plush white bed, soft film grain"),
    ("AFTER-HOURS VELVET", "moody candlelit lounge, deep burgundy velvet couch, elegant black lace dress, warm rim lighting, intimate cinematic shadows"),
    ("LATE NIGHT GAMER GIRL", "glowing RGB gaming setup, pastel purple headset resting on neck, cropped fitted top, playful wink toward camera, bokeh monitor lights"),
    ("LUXURY HOTEL SUITE", "panoramic night city view from penthouse balcony, silk champagne robe, soft warm chandelier glow, high-fashion editorial aesthetic"),
    ("SUNSET POOL CLUB", "golden hour sunset poolside, chic black minimalist swimwear, wet hair strands, warm sun flare, luxury resort vibe"),
    ("VIP SECRET VAULT", "dramatic studio spotlight against dark backdrop, satin gloves, mysterious alluring gaze over shoulder, high-contrast 85mm portrait")
]

theme_name, theme_desc = themes[day_index % len(themes)]
anchor = "Portrait of Vesper Vale, striking 23-year-old woman with dark raven hair, subtle violet-tinted eyes, soft porcelain skin, confident alluring gaze, 85mm lens, f/1.8, ultra-detailed skin texture, photorealistic, 8k"

# 1. Auto-Generate Today's 5 Fresh Image & Video Prompts
with open("today_prompts.txt", "w") as f:
    f.write(f"=== AUTONOMOUS DAILY PROMPT PACK: {theme_name} (GEN #{gen}) ===\n\n")
    shots = [
        ("SHOT 1 — TIKTOK/REELS VIRAL HOOK (CLOSE-UP)", f"{anchor}, {theme_desc}, close-up eye contact with a subtle knowing smirk, shallow depth of field."),
        ("SHOT 2 — INSTAGRAM FEED MAGNET (HALF-BODY)", f"{anchor}, {theme_desc}, candid half-body pose leaning forward slightly, natural inviting expression."),
        ("SHOT 3 — STORY TEASER / POLL BACKGROUND", f"{anchor}, {theme_desc}, looking back over shoulder toward camera, moody dramatic lighting, negative space at top for text."),
        ("SHOT 4 — FANVUE VIP EXCLUSIVE DROP", f"{anchor}, {theme_desc}, intimate low-angle cinematic shot, intense eye contact, luxury editorial mood."),
        ("SHOT 5 — 5-SEC IMAGE-TO-VIDEO MOTION PROMPT", "Subtle natural motion: slow blink, gentle head tilt toward camera, soft breathing movement, hair swaying slightly, smooth 24fps push-in, keep face 100% consistent.")
    ]
    for title, p in shots:
        f.write(f"[{title}]\n{p}\n\n")

# 2. Auto-Generate Today's 15-Minute Autonomous Checklist
with open("daily_play.txt", "w") as f:
    f.write(f"=== TODAY'S 15-MINUTE AUTONOMOUS CASH ROUTINE ({theme_name}) ===\n")
    f.write(f"Live Hub: {state['live_hub']} | Fanvue: https://fanvue.com")
    f.write("[MIN 0–5: GENERATE & ANIMATE]\n")
    f.write("  1. Paste Shot #1 & #2 from today_prompts.txt into your image generator.\n")
    f.write("  2. Animate Shot #1 using Shot #5 (5-sec loop).\n\n")
    f.write("[MIN 5–10: POST & ROUTE TRAFFIC]\n")
    f.write("  3. Post the 5-sec loop to TikTok + IG Reels using today's hook from scripts.txt.\n")
    f.write("  4. Post Shot #2 to Threads/FB with a 1-line question + link in comments.\n\n")
    f.write("[MIN 10–15: CONVERT & LOG WINS]\n")
    f.write("  5. Send today's scheduled message from mass_dm.txt on Fanvue.\n")
    f.write("  6. Type 'win tiktok' or 'win ig sub' in Termux when clicks/subs hit so the site auto-ranks your winner.\n")

print(f"[AUTONOMOUS ENGINE] Generated today's {theme_name} pack -> today_prompts.txt & daily_play.txt")
