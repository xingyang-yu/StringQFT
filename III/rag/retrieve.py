"""Rank Volume V sections with a local lexical search."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
WORDS = re.compile(r"[a-z0-9]+", re.IGNORECASE)
STOP = set("a an the to in of and or is for why how what does with on from as".split())


def terms(text):
    return [word.lower() for word in WORDS.findall(text) if word.lower() not in STOP]


def retrieve(query, limit=3):
    records = [json.loads(line) for line in (HERE / 'sections.jsonl').read_text().splitlines()]
    words = set(terms(query))
    documents = [Counter(terms(row['text_tex'])) for row in records]
    frequency = Counter(word for doc in documents for word in words if word in doc)
    ranked = []
    for row, doc in zip(records, documents):
        title = set(terms(row['title']))
        score = sum(
            math.log1p(len(documents) / (1 + frequency[word]))
            * (3 * (word in title) + doc[word] / (3 + doc[word]))
            for word in words
        )
        if score:
            ranked.append((score, row))
    ranked.sort(key=lambda pair: pair[0], reverse=True)
    return [row for _, row in ranked[:limit]]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query')
    parser.add_argument('--limit', type=int, default=3)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('--limit must be positive')
    print(json.dumps(retrieve(args.query, args.limit), ensure_ascii=False, indent=2))
