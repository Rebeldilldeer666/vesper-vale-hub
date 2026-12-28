import datetime

print("\n" + "=" * 58)
print("  VESPER VALE // 3-DAY FINAL SPRINT ARSENAL (DEC 28 - DEC 31)")
print("=" * 58)

sprint = [
    ("DAY 1 (DEC 28) - HOOK & CURIOSITY", [
        ("TikTok/Reels 1", "They said you need a $10k camera rig to run a top creator page. Built Vesper Vale from a phone. Link in bio."),
        ("TikTok/Reels 2", "POV: You found Vesper's private Fanvue before the Dec 31 vault lock 👀 -> https://www.fanvue.com/vesper_vail"),
        ("Threads/FB Drop", "AI creators are taking over 2027. Want in before the Dec 31 verification cutoff? Use code FV-1N4NQ2: https://fanvue.com/signup?referral=FV-1N4NQ2")
    ]),
    ("DAY 2 (DEC 29) - SOCIAL PROOF & FOMO", [
        ("TikTok/Reels 1", "New followers flooding in all week—dropping an exclusive night set inside the VIP vault tonight."),
        ("TikTok/Reels 2", "3 prompts I used to generate Vesper's cyber-noir look (full set in bio)."),
        ("Threads/FB Drop", "48 hours left before the Dec 31 creator deadline. Launch your page with my fast-track invite FV-1N4NQ2: https://fanvue.com/signup?referral=FV-1N4NQ2")
    ]),
    ("DAY 3 (DEC 30-31) - FINAL CUTOFF PUSH", [
        ("TikTok/Reels 1", "FINAL CALL: Locking early-bird VIP access at midnight Dec 31. Grab your spot now -> https://www.fanvue.com/vesper_vail"),
        ("TikTok/Reels 2", "Behind the scenes of DezRebel Brain—how one autonomous script runs Vesper 24/7."),
        ("Threads/FB Drop", "Last day to lock in your creator account under code FV-1N4NQ2 before the Dec 31 cutoff -> https://fanvue.com/signup?referral=FV-1N4NQ2")
    ])
]

for day, posts in sprint:
    print(f"\n>>> {day}")
    for plat, copy in posts:
        print(f"  [{plat}] {copy}")

print("\n" + "=" * 58 + "\n")
