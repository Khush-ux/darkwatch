# Darkwatch

Darkwatch is a small, offline prototype for searching and triaging dark-web chatter. Ask a question in plain English and it finds related posts, adds a rough risk rating, and gives you a short summary to review.

I built it to learn how search works on short, messy text full of slang. There are no API keys or live data sources to configure: the included collection is entirely fictional and handwritten. The 25 sample posts in `data/posts.json` mention fictional organizations. You can try your own data by putting it in the same format.

## Get started

From the project folder, install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Ask a question:

```bash
python ask.py "who is selling bank data"
python ask.py "is there ransomware aimed at hospitals"
```

Or run the other included tools:

```bash
python watch.py
python evaluate.py
python checks.py
```

`watch.py` checks the names in `data/watchlist.txt` and prints matching posts in date order, with a risk rating for each. `evaluate.py` compares the search methods against a small set of test questions and writes the results to `results.csv`. `checks.py` runs the project checks.

## How it works

- `store.py` loads the posts and splits longer text into overlapping chunks.
- `search.py` ranks those chunks using TF-IDF, BM25, or a blend of both rankings.
- `risk.py` looks for weighted phrase groups related to leaks, stolen access, ransomware, fraud, exploit sales, attacks for hire, and insider activity.
- `ask.py` shows the matching evidence and builds a brief summary from the returned posts.

## Search evaluation

The evaluation uses 25 hand-written questions phrased differently from the sample posts. All three methods currently tie:

| Method | Recall@1 | Recall@3 | Recall@5 | MRR |
|---|---:|---:|---:|---:|
| TF-IDF | 0.84 | 0.96 | 0.96 | 0.89 |
| BM25 | 0.84 | 0.96 | 0.96 | 0.89 |
| Blend | 0.84 | 0.96 | 0.96 | 0.89 |

With only 25 short posts, that tie does not tell us that one method is better. The scores are recorded in `results.csv`, and the evaluation script prints questions that each method misses in its top three results.

One missed question asks about identity documents that can pass an exchange's checks. The matching post says “fake passports and ID scans,” so basic word matching does not connect the two. Trying sentence embeddings would be a useful next experiment.

## Limitations

- Phrase-based risk ratings can miss slang, code words, and misspellings.
- Word matching finds shared terms, not necessarily shared meaning.
- The test set is small and hand-written, so its scores may be optimistic.
- Treat risk ratings as a way to sort items for review, not as a verdict.

## Where to go next

- Try sentence embeddings and see whether they find the missed result.
- Test against a larger, messier collection and a broader question set.
- Explore generating summaries from retrieved evidence.
- Add a simple web interface.
