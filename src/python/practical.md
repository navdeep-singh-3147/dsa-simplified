title: How practical coding works
lead: AI teams often ask you to build a small tool that works. It starts easy, then grows in parts. The array patterns are still there, but you have to find them yourself.
---
## What is different
| | Classic problem | Practical coding |
|---|---|---|
| **Question** | "Longest subarray with ..." | "Split documents into chunks for our search" |
| **Hard part** | Seeing the trick | Clear rules, unusual inputs, code that is easy to change |
| **Shape** | One question | Three or four parts that build on each other |
| **They look at** | Correct and fast | Names, small functions, errors, tests |

## How to work
@steps
1. **Agree on the rules.** Input, output, and what happens with an empty or wrong input.
2. **Write part 1 as simply as possible,** and run it on one example.
3. **Write two or three `assert` lines.** One normal case, one edge case.
4. **For each new part,** say what changes, then change one small function.
5. **Do not build for the future.** Say what you would add, and wait until they ask.
@end

## Session 1: chunk documents for RAG
A search system splits long documents into chunks before it creates embeddings.

### Part 1. Fixed size
```python run Simple slices
def chunk(tokens, size):
    return [tokens[i:i + size] for i in range(0, len(tokens), size)]

print(chunk([1, 2, 3, 4, 5, 6, 7], 3))
```

@trick range(0, n, step) with a slice makes blocks
A slice past the end gives a shorter list and no error, so the last block needs no special case. You will use this line for batches, pages and chunks.
@end

### Part 2. "Now let neighbouring chunks overlap"
Each chunk should repeat the last tokens of the one before, so that no sentence loses its context. The start then moves by `size - overlap`.

@trace chunk_tokens.py | Chunks with overlap
win tokens: start .. min(start + size, len(tokens)) - 1
hide: size, overlap
run: chunk_tokens([1, 2, 3, 4, 5, 6, 7], 4, 1) | Normal case
run: chunk_tokens([1, 2, 3, 4, 5, 6], 4, 2) | Half overlap
run: chunk_tokens([1, 2], 4, 1) | Shorter than one chunk
---
def chunk_tokens(tokens, size, overlap):
    if size <= 0 or not 0 <= overlap < size:        #: Stop: with this input the loop could not move. || The input is allowed. The start will move by {size} − {overlap} = {size - overlap}.
        raise ValueError("need 0 <= overlap < size")
    out = []
    for start in range(0, len(tokens), size - overlap):
        out.append(tokens[start:start + size])      #: Take up to {size} tokens from index {start}: {tokens[start:start + size]}
        if start + size >= len(tokens):             #: This chunk reached the end. Stop, or the next one would hold only repeated tokens. || There are more tokens. Continue.
            break
    return out                                      #: {len(out)} chunk(s).
@end

**What they are testing:** `overlap = size` makes the step 0, and `range` fails. `overlap > size` makes the step negative, and you silently return nothing. Your check covers both.

### Part 3. "Do not cut sentences"
Now the input is a list of sentences with their lengths. Fill a chunk until the next sentence does not fit.

```python run Pack whole sentences
def pack(sentences, limit):
    """sentences: list of (text, tokens). Returns lists of texts with at most `limit` tokens."""
    out, current, used = [], [], 0
    for text, n in sentences:
        if current and used + n > limit:      # does not fit: close this chunk
            out.append(current)
            current, used = [], 0
        current.append(text)                  # a sentence longer than the limit stands alone
        used += n
    if current:                               # do not forget the last one
        out.append(current)
    return out

print(pack([("A", 4), ("B", 5), ("C", 3), ("D", 12), ("E", 2)], 10))
```

@trick After the loop, save what is left
Every "collect until full" loop has this trap: the last group is never closed inside the loop. Look at the end of the loop first when a result misses its last item.
@end

Say it openly: sentence D has 12 tokens and the limit is 10. The code keeps it whole. Ask if they would rather split it or raise an error.

### Part 4. "Write a test"
```python run Tests that show you think about the edges
def chunk_tokens(tokens, size, overlap):
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("need 0 <= overlap < size")
    out = []
    for start in range(0, len(tokens), size - overlap):
        out.append(tokens[start:start + size])
        if start + size >= len(tokens):
            break
    return out

assert chunk_tokens([], 4, 1) == []
assert chunk_tokens([1, 2], 4, 1) == [[1, 2]]
for n in range(1, 40):                                   # a rule that must always hold
    doc = list(range(n))
    cs = chunk_tokens(doc, 7, 2)
    assert cs[0] + [t for c in cs[1:] for t in c[2:]] == doc     # nothing lost, nothing added
    assert all(a[-2:] == b[:2] for a, b in zip(cs, cs[1:]))      # the overlap is right
try:
    chunk_tokens([1], 3, 3); print("no error raised")
except ValueError as e:
    print("all tests pass, and a wrong overlap raises:", e)
```

A rule that you check for many sizes finds more bugs than three examples.

## Session 2: join two search results
A hybrid search returns one list from keywords and one from vectors. Join them.

**Part 1.** The scores cannot be compared, so use the ranks. Each document gets `1 / (60 + rank)` points from each list. This is called reciprocal rank fusion.

```python run Reciprocal rank fusion
def fuse(result_lists, k):
    points = {}
    for lst in result_lists:
        for rank, doc in enumerate(lst, 1):
            points[doc] = points.get(doc, 0) + 1 / (60 + rank)
    return sorted(points, key=points.get, reverse=True)[:k]

keyword = ["faq", "pricing", "refund"]
vector = ["pricing", "terms"]
print(fuse([keyword, vector], 3))
```

**Part 2. "Keep only one chunk per document."** Walk through the sorted list with a set of documents that you have seen:

```python run Remove duplicates and keep the order
chunks = [("doc1", "c4"), ("doc2", "c1"), ("doc1", "c7"), ("doc3", "c2")]
seen, out = set(), []
for doc, c in chunks:
    if doc not in seen:
        seen.add(doc)
        out.append((doc, c))
print(out)
print(list(dict.fromkeys([3, 1, 3, 2, 1])))      # the short way for plain values
```

@trick list(dict.fromkeys(a)) removes duplicates and keeps the order
`list(set(a))` may change the order. A dict keeps the order in which keys were added.
@end

**Part 3. "How good is it?"** They may ask for precision and recall at k. The [problem set](#problems) has this task with tests.

## Session 3: the last messages that fit
A chat has a limit for its context. Keep the newest messages whose tokens fit, in their original order.

```python run A window from the end
def fit(messages, limit):
    """messages: list of (role, tokens), oldest first."""
    used, start = 0, len(messages)
    while start > 0 and used + messages[start - 1][1] <= limit:
        start -= 1
        used += messages[start][1]
    return messages[start:], used

chat = [("system", 50), ("user", 400), ("assistant", 900), ("user", 100), ("assistant", 300)]
print(fit(chat, 1300))
print(fit(chat, 200))
```

**Part 2. "Always keep the system message."** Take it out first, lower the limit by its size, and call `fit` for the rest. Because the function is small, this needs two lines and no rewrite.

**Edge case to name:** if even the newest message does not fit, the result is empty. Ask whether to cut that message or to raise an error.

## Session 4: moving average of latency
Requests arrive one at a time. After each, return the average of the last `n`.

```python run A window over a stream
from collections import deque

class MovingAverage:
    def __init__(self, n):
        self.n, self.q, self.total = n, deque(), 0

    def add(self, x):
        self.q.append(x)
        self.total += x
        if len(self.q) > self.n:
            self.total -= self.q.popleft()    # the oldest leaves
        return self.total / len(self.q)

m = MovingAverage(3)
print([round(m.add(x), 1) for x in [120, 80, 100, 400, 90]])
```

The list is not complete here, so you keep only the last `n` values. This is the [fixed window](#sliding-window) again, with a deque in place of indexes.

@say A closing sentence that sounds like a colleague
"It works for these cases. If this went live, I'd add a log line for sentences over the limit, and test it on real documents." Name one or two next steps, not ten.
@end

## Practise
{{chunk_tokens}} {{pad_batch}} {{recall_at_k}} {{fuse_results}}
