title: Memory and speed
lead: How Python frees memory, why it is slow, and what you do about it, in the right order.
---
## How does Python free memory?
Every object has a counter: how many names and containers point to it? If the counter falls to 0, the object is freed at once. This is **reference counting**.

```python run The object goes when its last name goes
import weakref

class Doc:
    pass

d = Doc()
watch = weakref.ref(d)           # looks at the object, but does not count
other = d
del d
print(watch() is not None)       # `other` still holds it
del other
print(watch() is None)           # freed at once
```

**What about two objects that point to each other?** Their counters never reach 0. For them there is a second helper, the **garbage collector**. From time to time it searches for groups that nobody outside can reach.

```python run A circle
import gc, weakref

class Node:
    pass

a, b = Node(), Node()
a.other, b.other = b, a          # a circle
watch = weakref.ref(a)
del a, b
print("still there:", watch() is not None)
gc.collect()
print("after gc:   ", watch() is not None)
```

(The automatic collector could also come earlier. In this short example, it does not.)

## Why does my service need more and more memory?
| Reason | Fix |
|---|---|
| A cache without a limit | `lru_cache(maxsize=...)` |
| A global list that only grows | `deque(maxlen=...)` |
| `loss` stored with its whole graph in PyTorch | `loss.item()` |
| A slice of a large array keeps the whole array | `part.copy()` |
| A closure or a callback that holds a large object | Delete it, or use `weakref` |

To find the place, use `tracemalloc`:

```python run Which line takes the memory?
import tracemalloc
tracemalloc.start()
big = [str(i) for i in range(100_000)]
small = [1, 2, 3]
top = tracemalloc.take_snapshot().statistics("lineno")[0]
print("more than 5 MB in one line:", top.size > 5_000_000)
tracemalloc.stop()
```

## Small objects are expensive
```python run What does a number cost?
import sys
import numpy as np
print(sys.getsizeof(1), "bytes for one int")
a = np.arange(1000, dtype=np.int64)
print(a.nbytes // 1000, "bytes for one number in NumPy")
```

In a list, there are 8 more bytes for the address. So a list with a million numbers needs about 36 MB, and the NumPy array 8 MB.

## Why is Python slow?
For `a + b`, Python must look up both types, find the right method, and make a new object, for every single addition. NumPy does this check once for the whole array. That is why [loops without Python](#np-loops) are so much faster.

## Make it faster, in this order
@steps
1. **Measure.** `python -m cProfile -s cumtime app.py` shows where the time goes. Your guess is mostly wrong.
2. **A better algorithm.** A set in place of a list, sorting in place of comparing all pairs.
3. **Do not do it twice.** A cache.
4. **Built-in functions:** `sum`, `sorted`, `"".join`, `Counter`. They run in C.
5. **NumPy** for numbers.
6. **Several at the same time:** [threads, processes, async](#pa-conc).
7. **Another language** for the last small part: Numba, Cython, Rust.
@end

```python run A list or a set
import timeit
xs = list(range(10_000))
s = set(xs)
slow = min(timeit.repeat(lambda: 9_999 in xs, number=200, repeat=3))
fast = min(timeit.repeat(lambda: 9_999 in s, number=200, repeat=3))
print("the set is more than 50 times faster:", slow > 50 * fast)
```

@trick Measure, then change one thing
Say "I would profile first" before you suggest anything. It is the answer that interviewers wait for, and it protects you from making the wrong line faster.
@end

## What costs what?
| Operation | List | Dict, set |
|---|---|---|
| `x in c` | O(n) | O(1) |
| Add at the end | O(1) | O(1) |
| Add or remove at the front | O(n), `deque`: O(1) | |
| `c[i]`, `d[k]` | O(1) | O(1) |
| Slice with k items | O(k) | |

@say "How does a dict work inside?"
"It computes the hash of the key, and the hash gives a place in a table. If this place is taken by another key, it looks at the next places, and `==` decides. So a lookup is O(1) on average. Keys must not change, otherwise their hash would no longer fit their place."
@end

## Common mistakes
- **`del x` frees the object.** No, it removes one name.
- **`pop(0)` in a loop.** Use a deque.
- **Making code faster without measuring.**
- **Text with `+=` in a loop.** Use `"".join`.

## Practise
{{lru_cache}} {{memoize}} {{rate_limiter}}
