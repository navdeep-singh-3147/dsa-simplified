title: All heap tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [k best](#hp-topk) | Min heap with the k largest. The weakest is on top | O(n log k), O(k) |
| [Merge k lists](#hp-merge) | Heap with the fronts. Push the next one of the same list | O(N log k), O(k) |
| [Median](#hp-two) | Two heaps, sizes differ by at most 1 | O(log n) add, O(1) read |
| [Most urgent first](#hp-greedy) | Take the best, push it back later | O(n log n) |
| [Beam search](#hp-beam) | Extend all k, keep the k best | O(steps · k · V log k) |
| [Build and heapsort](#hp-sort) | Sink from the back: O(n). Swap the largest to the end | O(n log n) |

## Every trick
@@TRICKS Heaps@@

## Code to write without thinking
```python Lines that save time
heapq.heapify(a)                               # O(n)
heapq.heappush(h, (-score, i, item))           # max heap with a safe entry
if len(h) > k: heapq.heappop(h)                # keep k
heapq.nlargest(k, items, key=...)              # the short way
heapq.heappushpop(h, x)                        # push, then pop
parent, left, right = (i - 1) // 2, 2 * i + 1, 2 * i + 2
```

## Before you say "done"
1. Min heap or max heap: who must leave first?
2. Did you turn the minus back?
3. Can two priorities be equal?
4. Did you compare it with sorting and quickselect?
