import json, subprocess
with open("data/state.json") as f:
    s = json.load(f)
print("\n================ ⚡ VESPER GOD MODE COMMAND CENTER ⚡ ================")
print(f"GENERATION : #{s['gen']} (Auto-evolving every 60 mins)")
print(f"LIVE HUB   : {s['live_hub']}")
print(f"FANVUE VIP : {s['fanvue_url']}")
print(f"REFERRAL   : {s['referral_url']} (Code: {s['referral_code']})")
print("\n--- CHANNEL LEADERBOARD ---")
for ch, d in sorted(s["channels"].items(), key=lambda x: (x[1]["subs"], x[1]["clicks"]), reverse=True):
    print(f"  • {ch.upper():<10} | Clicks: {d['clicks']:<4} | Paid Subs: {d['subs']}")
print("\n--- WARP COMMANDS ---")
print("  god              -> Open this dashboard & force-evolve a new hook")
print("  win tiktok       -> Log a TikTok click (+1)")
print("  win tiktok sub   -> Log a TikTok PAID SUBSCRIBER (+1)")
print("  cat scripts.txt  -> View 10 viral hooks")
print("  cat dm_closers.txt -> View DM closers & PPV tip menu")
print("  cat tiers.txt    -> View Fanvue bio & pricing bundles
  cat prompts.txt  -> View FLUX & video generation prompts
  cat mass_dm.txt      -> View 7-day Fanvue mass-DM PPV sequence
  cat today_prompts.txt -> View auto-generated 5-shot daily prompt pack
  cat daily_play.txt    -> View 15-minute daily execution checklist")
print("=====================================================================\n")
subprocess.run(["python", "autopilot.py"], check=False)
