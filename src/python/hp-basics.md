title: How heaps work
lead: A heap always knows its smallest item. Nothing else is promised, and that is why it is so fast.
---
## The idea
In a hospital, the next patient is not the one who came first, but the one who needs help most. New patients arrive all the time. You do not have to sort the whole waiting room. You only have to know **who is next**.

A heap is a tree with one rule: **every parent is at most as large as its children**. So the smallest item is always at the top.

@tree 1 3 2 7 4 5 | hi=1 | The smallest value is at the top. 3 and 2 are not sorted, and that is fine.

## The heap is a list
There are no nodes and no arrows. The levels are written one after the other into a list. The position tells you who belongs to whom:

```text The tree above, as a list
value       1  3  2  7  4  5
position    0  1  2  3  4  5

children of i    2i + 1 and 2i + 2       children of 1 are at 3 and 4: values 7 and 4
parent of i      (i - 1) // 2            parent of 5 is at 2: value 2
```

## In Python
```python run heapq works on a normal list
import heapq

h = [5, 1, 4]
heapq.heapify(h)                    # make a heap: O(n)
heapq.heappush(h, 2)                # add: O(log n)
print(h[0])                         # look at the smallest: O(1)
print(heapq.heappop(h))             # take the smallest: O(log n)
print(heapq.nsmallest(2, [5, 1, 4, 2]), heapq.nlargest(2, [5, 1, 4, 2]))
```

| Operation | Heap | Sorted list | Normal list |
|---|---|---|---|
| Look at the smallest | O(1) | O(1) | O(n) |
| Take the smallest | O(log n) | O(1) at the end | O(n) |
| Add | O(log n) | O(n) | O(1) |
| Build from n items | O(n) | O(n log n) | O(1) |
| Find any item | O(n) | O(log n) | O(n) |

@trick Python has only a min heap
For a max heap, store negative numbers: `heappush(h, -x)`, and read with `-h[0]`. For pairs, use `(-score, name)`.
@end

@trick Three parts in an entry
Use `(priority, number, object)`. The number (a counter) decides when two priorities are equal. Without it, Python compares the objects and raises a TypeError. It also keeps the order of arrival.
@end

## How push and pop work
- **Push:** put the new value at the end. While it is smaller than its parent, swap both. It rises.
- **Pop:** take the top away and put the last value there. While it is larger than a child, swap it with the **smaller** child. It sinks.

Both move along one path of the tree, so they need about log₂ n steps. For a million items that is 20.

@ladder my_heap

@dry my_heap

## When do you need a heap?
You need the smallest or largest item **again and again**, while items are added or removed. If you need it only once, use `min`. If all data is there from the start and nothing changes, sort it.

## Common mistakes
- **Thinking that the list is sorted.** Only `h[0]` is sure.
- **`h.append(x)` or `h.sort()`** on a heap. Use `heappush`. A sorted list is a valid heap, but an append breaks the rule.
- **Forgetting the minus** when you read from a max heap.
- **Changing an item inside the heap.** Push a new entry and ignore the old one when it comes out. Dijkstra's algorithm in the topic Graphs does this.
