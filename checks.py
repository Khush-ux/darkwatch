from store import split, pieces
from search import tfidf, bm25, blend, top, docorder
from risk import rate

# quick sanity checks, run with: python checks.py

assert len(split("short post here")) == 1
long = " ".join(str(i) for i in range(150))
parts = split(long)
assert len(parts) > 1
assert parts[0].split()[45] == parts[1].split()[0], "pieces should overlap"

rows = pieces()
for make in (tfidf, bm25):
    found = docorder(rows, make(rows)("ransomware affiliate slots"))
    assert found[0] == 3, make

mix = blend([tfidf(rows), bm25(rows)])
assert len(top(rows, mix("ddos for hire"), k=3)) > 0
assert top(rows, mix("zzzz qqqq"), k=3) == []

assert rate("ransomware affiliate leak site countdown")[0] == "high"
assert rate("nice weather today")[0] == "none"

print("all checks passed")
