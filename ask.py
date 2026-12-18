import sys

from store import pieces
from search import tfidf, bm25, blend, top
from risk import rate

order = {"high": 3, "medium": 2, "low": 1, "none": 0}

question = " ".join(sys.argv[1:]).strip()
if not question:
    question = input("What do you want to know? ")

rows = pieces()
find = blend([tfidf(rows), bm25(rows)])
hits = top(rows, find(question), k=4)

if not hits:
    print("Nothing in the collection matches that question.")
    sys.exit(0)

print()
print("Question:", question)
print("-" * 60)

worst = "none"
tags = set()
for n, h in enumerate(hits, 1):
    level, total, found = rate(h["text"])
    tags.update(found)
    if order[level] > order[worst]:
        worst = level
    print(f"{n}. post {h['id']}  {h['source']}  {h['date']}  risk {level}")
    print("   " + h["text"])
    print()

dates = sorted(h["date"] for h in hits)
sources = sorted(set(h["source"] for h in hits))
print("-" * 60)
print(f"Summary: {len(hits)} related posts from {', '.join(sources)}, "
      f"between {dates[0]} and {dates[-1]}.")
if tags:
    print("What they point to:", ", ".join(sorted(tags)) + ".")
print("Worst post rated:", worst)
print("Everything above comes from the posts listed, check them before acting.")
