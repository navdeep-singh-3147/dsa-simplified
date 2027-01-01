title: Build a small search
lead: Keyword search, embedding search, mixing both, and removing copies. A RAG interview often asks you to build exactly these four pieces.
---
## The idea
You look for a book in a library. You can search the **catalogue** for an exact word, or ask the **librarian** who understands what you mean. The catalogue finds "error E-4012" at once. The librarian understands that "my screen stays dark" belongs to "display problems". Good systems ask both.

@flow From question to context
col: q | Question | text | b | What the user typed.
col: k | Keyword search | BM25 | a | Finds exact words, names and codes. ;; v | Vector search | embeddings | a | Finds the same meaning in other words.
col: f | Fuse | ranks | a | One list from two. Scores cannot be compared, ranks can.
col: d | Remove copies | MMR | a | Different facts in place of the same one five times.
col: r | Context | tokens | g | The best chunks that fit into the limit.
edge: q>k, q>v, k>f, v>f, f>d, d>r
@end

The question goes to both searches at the same time. Each returns a ranked list. The lists are joined by [rank fusion](#practical), near copies are removed, and the best chunks that fit into the token limit go to the model.

## Worked example 1: keyword search
Three rules make a good keyword score:

1. A word that is **rare** tells more than a common one.
2. A word that appears **more often** helps, but each time less.
3. A **long** document must not win only because it is long.

@ladder bm25

@dry bm25

@trick Turn the table around
In place of "document → words", store "word → documents". This is the **inverted index**. A query then touches only documents that can have a score. The same turn helps for tags, for shared products and for spam words.
@end

## Worked example 2: different results
@ladder mmr

@dry mmr

@trick Update with the newest, not with all
Keep the largest similarity for each document, and compare only with the last choice. The same trick makes k-means++ and Prim's tree fast.
@end

## Put it together
```python run A small hybrid search
import numpy as np
from collections import Counter
from math import log

docs = ["reset your password in the settings page",
        "error E-4012 means the disk is full",
        "how to change a forgotten login secret",
        "change your password in the settings",
        "prices and plans"]

def words(text):
    return text.lower().split()

def keyword(query):
    n, parts = len(docs), [Counter(words(d)) for d in docs]
    def idf(w):
        have = sum(w in p for p in parts)
        return log(1 + (n - have + 0.5) / (have + 0.5))
    return [sum(idf(w) * p[w] / (p[w] + 1.5) for w in words(query)) for p in parts]

def embed(text):                                     # a stand-in for a real embedding model
    topics = [{"password", "login", "secret", "forgotten", "reset"}, {"error", "disk", "full"}, {"prices", "plans"}]
    v = np.array([sum(w in t for w in words(text)) + 0.1 for t in topics])
    return v / np.linalg.norm(v)

def ranks(scores):
    return [i for i in np.argsort(-np.array(scores), kind="stable").tolist() if scores[i] > 0]

def hybrid(query, k=3):
    vector = [float(embed(query) @ embed(d)) for d in docs]
    total = Counter()
    for order in (ranks(keyword(query)), ranks(vector)):
        for place, i in enumerate(order, 1):
            total[i] += 1 / (60 + place)             # only the place counts, not the score
    return [docs[i] for i, _ in total.most_common(k)]

for q in ("E-4012", "forgotten password"):
    print(q, "->", hybrid(q, 1))
```

## Fit it into the limit
```python run Take the best chunks until the limit
def fit(chunks, limit):
    """chunks: (score, tokens, text)"""
    out, used = [], 0
    for score, size, text in sorted(chunks, reverse=True):
        if used + size <= limit:                     # skip a chunk that is too large, but go on
            out.append(text)
            used += size
    return out

print(fit([(0.9, 50, "A"), (0.8, 70, "B"), (0.7, 40, "C")], 100))
```

@say Three sentences that show experience
"First I would measure recall: is the right chunk found at all? If not, no prompt can help. Then I would look at the chunks that were found but are wrong." This tells the interviewer that you have done it before.
@end

## Common mistakes
- **Adding BM25 and cosine scores.** They have different ranges. Use ranks, or bring both to the range 0 to 1 first.
- **Different word splitting** for documents and for the query.
- **A document without the right to see it.** Filter by user **before** the search, not after it.
- **Cutting in the middle of a sentence.** See [chunks with overlap](#practical).

## Practise
{{bm25}} {{mmr}} {{fuse_results}} {{recall_at_k}} {{top_k_docs}}
