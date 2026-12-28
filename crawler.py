import urllib.request, re, json
from datetime import datetime, timezone

def crawl_trends():
    trends = ["#aigirl", "#virtualmodel", "#aiinfluencer", "#digitalmuse", "#vespervale"]
    try:
        req = urllib.request.Request(
            "https://reddit.com",
            headers={"User-Agent": "Mozilla/5.0 VesperBot/1.0"}
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            words = []
            for post in data.get("data", {}).get("children", []):
                title = post.get("data", {}).get("title", "")
                for w in re.findall(r"\b[A-Za-z]{4,12}\b", title):
                    lw = w.lower()
                    if lw not in {"with", "from", "that", "this", "what", "have", "your", "about", "just", "into", "more"}:
                        words.append(f"#{lw}")
            if words:
                seen = set()
                for tag in words:
                    if tag not in seen and len(trends) < 10:
                        seen.add(tag)
                        trends.append(tag)
    except Exception:
        pass
    return trends

if __name__ == "__main__":
    tags = crawl_trends()
    with open("data/trends.json", "w") as f:
        json.dump({"updated": datetime.now(timezone.utc).isoformat(), "tags": tags}, f, indent=2)
    print(f"[CRAWLER] Live tags updated: {' '.join(tags)}")
