title: All design tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Design | Structures | Cost |
|---|---|---|
| [Random set](#de-basics) | dict (positions) + list, swap with the last | O(1) |
| [LRU cache](#de-cache) | dict + doubly linked list, or `OrderedDict` | O(1) |
| [LFU cache](#de-cache) | dict + one ordered group for each count, and `low` | O(1) |
| [Hit counter](#de-time) | ring with one counter for each second | O(1) |
| [Rate limiter](#de-time) | dict of queues, or a token bucket | O(1) on average |
| [Snapshots](#de-more) | list of changes for each position + `bisect` | O(log n) |
| [News feed](#de-more) | lists of posts + heap with the newest | O(f) |
| [Semantic cache](#de-ai) | vectors with length 1 + `OrderedDict` | O(n · d) |

## Every trick
@@TRICKS Design a data structure@@

## Code to write without thinking
```python Lines that save time
d.move_to_end(key); d.popitem(last=False)                    # OrderedDict as LRU
node.prev.next, node.next.prev = node.next, node.prev        # take a node out
items[i], at[last] = last, i; items.pop(); del at[x]         # remove in O(1)
while q and q[0] <= now - window: q.popleft()                # time window
level = min(size, level + (now - last) * rate)               # token bucket
```

## Before you say "done"
1. Do all structures agree after every method?
2. Empty, full, the same key twice?
3. Is there a hidden O(n)?
4. What would you say about many servers, and about many threads?
