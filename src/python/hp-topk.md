title: The k best
lead: Keep a small heap with the k best items so far. On top is the weakest of them, and that is the one to beat.
---
## The idea
A talent show keeps the best 3 singers. When a new one sings, you compare her only with the **weakest** of the three. If she is better, she takes that place. You never have to compare her with the others.

So you need quick access to the weakest of the good ones. For the k **largest** values, that is the smallest: a **min** heap. For the k **smallest**, it is a **max** heap.

@trick It feels the wrong way round
k largest: min heap. k smallest: max heap (with minus). Ask yourself "who leaves first?". That one must be on top.
@end

## The template
```python Keep the k largest
heap = []
for x in items:
    heapq.heappush(heap, x)
    if len(heap) > k:
        heapq.heappop(heap)          # the weakest leaves
# heap[0] is the k-th largest
```

Time O(n log k), space O(k). You never hold more than k + 1 items, so it also works for data that does not fit into memory.

## Worked example 1: the k-th largest of a stream
@ladder kth_stream

@dry kth_stream

## Worked example 2: the closest points
This is the core of a nearest neighbour search: the points are vectors, and you want the k closest ones.

@ladder k_closest_points

@dry k_closest_points

## Worked example 3: the most frequent words
@ladder top_k_words

@dry top_k_words

@trick Two rules in one pair
Python compares pairs from left to right. `(-count, word)` means "high count first, then a to z". Put a minus before each number that should be large first.
@end

## Go deeper: one line for daily work
```python run nlargest and nsmallest
import heapq

docs = [("a", 0.31), ("b", 0.92), ("c", 0.77), ("d", 0.64)]
print(heapq.nlargest(2, docs, key=lambda d: d[1]))
```

`nlargest` does exactly what the template does. Use it at work. In the interview, say that you know it, and then show the heap.

## Common mistakes
- **The wrong type of heap.** With a max heap for the k largest, you throw away the best ones.
- **`heapq.heappop` before the push.** Then a good item can leave too early.
- **Sorting the answer** when the order does not matter. Ask.

## Practise
{{kth_stream}} {{k_closest_points}} {{top_k_words}} {{kth_largest}} {{top_k_frequent}}
