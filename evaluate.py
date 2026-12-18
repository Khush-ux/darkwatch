import csv
import json

from store import pieces, folder
from search import tfidf, bm25, blend, docorder

rows = pieces()
questions = json.load(open(folder / "questions.json", encoding="utf-8"))

methods = {
    "tfidf": tfidf(rows),
    "bm25": bm25(rows),
}
methods["blend"] = blend([methods["tfidf"], methods["bm25"]])

table = []
for name, scorer in methods.items():
    hit1 = hit3 = hit5 = 0
    recip = 0.0
    misses = []
    for item in questions:
        ranked = docorder(rows, scorer(item["q"]))
        place = None
        for pos, pid in enumerate(ranked, 1):
            if pid in item["gold"]:
                place = pos
                break
        if place:
            recip += 1 / place
            hit1 += place <= 1
            hit3 += place <= 3
            hit5 += place <= 5
        if not place or place > 3:
            misses.append((item["q"], place))
    n = len(questions)
    table.append({"method": name, "recall1": round(hit1 / n, 2), "recall3": round(hit3 / n, 2),
                  "recall5": round(hit5 / n, 2), "mrr": round(recip / n, 2)})
    print(f"\n{name} missed the top 3 on {len(misses)} question(s):")
    for q, place in misses:
        print(f"   {q}  (found at {place})")

print()
print(f"{'method':8} {'recall@1':>9} {'recall@3':>9} {'recall@5':>9} {'mrr':>6}")
for r in table:
    print(f"{r['method']:8} {r['recall1']:>9} {r['recall3']:>9} {r['recall5']:>9} {r['mrr']:>6}")

with open("results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(table[0].keys()))
    w.writeheader()
    w.writerows(table)
