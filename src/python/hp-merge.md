title: Merge many sorted lists
lead: The next smallest item is always at the front of one of the lists. A heap holds just these fronts.
---
## The idea
Five queues lead to one door. In each queue, people stand sorted by age. To let them in from young to old, you only look at the first person of each queue. When somebody goes in, the next one in the **same** queue moves to the front.

## The template
```python Heap with the fronts
heap = [(a[0], i, 0) for i, a in enumerate(lists) if a]      # value, list, position
heapq.heapify(heap)
while heap:
    v, i, j = heapq.heappop(heap)
    out.append(v)
    if j + 1 < len(lists[i]):
        heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
```

Time O(N log k) for N items in k lists. The heap holds only k entries. So you can merge files that are larger than your memory.

## Worked example: merge k linked lists
@ladder merge_k_lists

@dry merge_k_lists

## Where you meet this
- **Databases and search engines** keep sorted files on disk and merge them in the background.
- **External sorting:** sort parts that fit into memory, write them to disk, then merge them.
- **Search over several servers:** each one returns its best results sorted. The front server merges them.

```python run heapq.merge does it for you
import heapq
import itertools

server_a = [0.95, 0.70, 0.20]            # each one is sorted, best first
server_b = [0.90, 0.85]
server_c = [0.60]
best = heapq.merge(server_a, server_b, server_c, reverse=True)
print(list(itertools.islice(best, 4)))   # reads only what it needs
```

## Go deeper: k pairs with the smallest sums
**Task.** Two sorted lists. Find the k pairs (one value from each) with the smallest sums. Think of it as many sorted lists: for each `a[i]`, the pairs with `b[0], b[1], ...` have rising sums.

```python run k smallest pairs
import heapq

def k_pairs(a, b, k):
    heap = [(x + b[0], i, 0) for i, x in enumerate(a[:k])] if b else []
    out = []
    while heap and len(out) < k:
        s, i, j = heapq.heappop(heap)
        out.append((a[i], b[j]))
        if j + 1 < len(b):
            heapq.heappush(heap, (a[i] + b[j + 1], i, j + 1))
    return out

print(k_pairs([1, 7, 11], [2, 4, 6], 3))
```

@trick See the hidden sorted lists
Many problems do not say "merge". A matrix with sorted rows, sums of pairs, multiples of 2, 3 and 5: each of them is a set of sorted lists.
@end

## Common mistakes
- **Objects in the heap without a number.** Equal values raise a TypeError.
- **Forgetting to push the next item** of the same list.
- **Empty lists** at the start.

## Practise
{{merge_k_lists}} {{kth_matrix}}
