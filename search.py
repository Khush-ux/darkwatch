import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def tfidf(rows):
    vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
    mat = vec.fit_transform([r["text"] for r in rows])

    def score(question):
        return cosine_similarity(vec.transform([question]), mat).ravel()

    return score


def bm25(rows, k1=1.5, b=0.75):
    vec = CountVectorizer(stop_words="english")
    tf = vec.fit_transform([r["text"] for r in rows]).tocsc().astype(float)
    n = tf.shape[0]
    df = np.asarray((tf > 0).sum(axis=0)).ravel()
    idf = np.log((n - df + 0.5) / (df + 0.5) + 1)
    length = np.asarray(tf.sum(axis=1)).ravel()
    avg = length.mean()
    look = vec.build_analyzer()

    def score(question):
        out = np.zeros(n)
        for term in look(question):
            j = vec.vocabulary_.get(term)
            if j is None:
                continue
            col = tf[:, j].toarray().ravel()
            out += idf[j] * col * (k1 + 1) / (col + k1 * (1 - b + b * length / avg))
        return out

    return score


def blend(scorers, k=60):
    # reciprocal rank fusion: each method votes by rank, not by raw score
    def score(question):
        total = np.zeros(0)
        for one in scorers:
            raw = one(question)
            order = np.argsort(-raw)
            ranks = np.empty(len(raw))
            ranks[order] = np.arange(1, len(raw) + 1)
            part = 1.0 / (k + ranks)
            part[raw <= 0] = 0
            total = part if total.size == 0 else total + part
        return total

    return score


def top(rows, scores, k=4):
    out = []
    for i in np.argsort(-scores)[:k]:
        if scores[i] > 0:
            row = dict(rows[i])
            row["score"] = round(float(scores[i]), 4)
            out.append(row)
    return out


def docorder(rows, scores):
    # ranked list of post ids, each post counted once at its best piece
    seen = []
    for i in np.argsort(-scores):
        if scores[i] <= 0:
            break
        pid = rows[i]["id"]
        if pid not in seen:
            seen.append(pid)
    return seen
