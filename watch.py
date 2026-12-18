from store import load, folder
from risk import rate

names = [line.strip() for line in open(folder / "watchlist.txt", encoding="utf-8") if line.strip()]
posts = load()

for name in names:
    mine = [p for p in posts if name.lower() in p["text"].lower()]
    print(f"\n{name}: {len(mine)} mention(s)")
    for p in sorted(mine, key=lambda p: p["date"]):
        level, total, tags = rate(p["text"])
        print(f"  {p['date']}  post {p['id']}  {p['source']}  risk {level}  {', '.join(tags)}")
