title: Build a heap, and heapsort
lead: Two questions about the inside of a heap: why is building it only O(n), and how do you sort with it in the same list?
---
## Two ways to build a heap
**One by one:** push n numbers. Each push can rise log n levels: O(n log n).

**From the back:** treat the list as an unfinished heap. Start with the last node that has a child and let it **sink**. Then the one before it, up to the top. This is `heapq.heapify`, and it is O(n).

```python run heapify, written by hand
def sink(a, i, n):
    while (c := 2 * i + 1) < n:              # the left child
        if c + 1 < n and a[c + 1] < a[c]:
            c += 1                           # the smaller child
        if a[i] <= a[c]:
            break
        a[i], a[c] = a[c], a[i]
        i = c

def heapify(a):
    for i in range(len(a) // 2 - 1, -1, -1):
        sink(a, i, len(a))
    return a

print(heapify([5, 3, 8, 1, 4]))
```

### Why is it only O(n)?
Most nodes are near the bottom, and there they can hardly sink.

| Nodes | How far can they sink? | Steps |
|---|---|---|
| n / 2 leaves | 0 | 0 |
| n / 4 | 1 | n / 4 |
| n / 8 | 2 | 2n / 8 |
| n / 16 | 3 | 3n / 16 |
| ... | ... | all together less than n |

With pushing, it is the other way around: the many nodes at the bottom can **rise** the whole way.

@trick Sink from the back, not from the front
A node may only sink if both parts below it are already heaps. So the order must be from the back to the front. The leaves are skipped, because a single node is always a heap.
@end

## Heapsort
The largest value of a max-heap is at place 0. In the sorted list, it belongs to the end. So swap both, make the heap one shorter, and repair the top.

@ladder heap_sort

@dry heap_sort

## Compare the sorting algorithms
| | Average | Worst case | Extra space | Stable |
|---|---|---|---|---|
| Heapsort | n log n | n log n | O(1) | No |
| Merge sort | n log n | n log n | O(n) | Yes |
| Quicksort | n log n | n² | O(log n) | No |
| Python's `sort` | n log n | n log n | O(n) | Yes |

@say "Why does nobody use heapsort, if it is so good?"
"It jumps between far places in the list, so the processor cannot load the data in advance. Quicksort reads neighbours and is mostly faster. Heapsort is used as a safety net: many libraries start with quicksort and change to heapsort if it goes wrong."
@end

## Change a value inside a heap
`heapq` cannot find or remove an item in the middle. Three ways out:

@steps
1. **Lazy deletion:** push the new entry, and ignore old ones when they come out. This is what [Dijkstra](#gr-weight) does.
2. **Mark as removed:** keep a counter or a set of removed items, and skip them at the top.
3. **A map from item to place,** and write the heap yourself. Only if they ask for it.
@end

```python run A priority queue with changes
import heapq

class Queue:
    def __init__(self):
        self.heap, self.now = [], {}

    def put(self, item, priority):
        self.now[item] = priority                # the newest priority counts
        heapq.heappush(self.heap, (priority, item))

    def take(self):
        while self.heap:
            p, item = heapq.heappop(self.heap)
            if self.now.get(item) == p:          # an old entry? skip it
                del self.now[item]
                return item

q = Queue()
q.put("train", 5)
q.put("test", 3)
q.put("train", 1)                                # more urgent now
print(q.take(), q.take(), q.take())
```

## Common mistakes
- **"Building a heap is O(n log n)."** With `heapify`, it is O(n).
- **Sinking with the wrong child.** It must be the smaller one in a min-heap, the larger one in a max-heap.
- **Forgetting the new length** after the swap. The sorted part would be pulled in again.

## Practise
{{heap_sort}} {{my_heap}} {{kth_largest}}
