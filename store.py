import json
from pathlib import Path

# run every script from inside the project folder so these paths resolve
folder = Path("data")


def load():
    with open(folder / "posts.json", encoding="utf-8") as f:
        return json.load(f)


def split(text, size=60, step=45):
    # long posts are cut into overlapping pieces so one hit does not drag a whole thread along
    words = text.split()
    if len(words) <= size:
        return [text]
    pieces = []
    for start in range(0, len(words), step):
        pieces.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return pieces


def pieces():
    rows = []
    for post in load():
        for part in split(post["text"]):
            rows.append({"id": post["id"], "source": post["source"],
                         "date": post["date"], "text": part})
    return rows
