title: How Python lists work
lead: A Python list is an array of addresses that grows by itself. This one fact explains which operations are fast, which are slow, and why copies surprise people.
---
## What an array is
An **array** keeps its items next to each other in memory, like seats in a row. Seat numbers start at 0. To reach seat 500, the computer does not walk past 499 seats. It calculates the place:

```text Where is nums[500]?
address of nums[500] = address of nums[0] + 500 × size of one place
```

One multiplication and one addition give the place, so reading `nums[i]` takes the same time for every `i`. That is O(1).

Python has no separate array type in daily use. The **list** plays that role, and in interviews "array" means a list. The one difference: a Python list stores the **addresses** of its items and not the items themselves. That is why one list can hold numbers and text together, and why [NumPy arrays](#numpy) are much faster for maths.

## What each operation costs
| Operation | Example | Cost | Why |
|---|---|---|---|
| Read or write | `a[i]`, `a[i] = 5` | O(1) | The place is calculated |
| Length | `len(a)` | O(1) | Python stores the length |
| Add at the end | `a.append(x)` | O(1) on average | There is usually free space |
| Remove at the end | `a.pop()` | O(1) | Nothing has to move |
| Add or remove at the front | `a.insert(0, x)`, `a.pop(0)` | O(n) | Every other item moves by one |
| Search | `x in a`, `a.index(x)` | O(n) | It checks one item after the other |
| Remove a value | `a.remove(x)` | O(n) | It searches, then moves the rest |
| Slice | `a[i:j]` | O(j − i) | It copies that part |
| Sort | `a.sort()` | O(n log n) | It compares and joins sorted parts |
| Minimum, maximum, sum | `min(a)`, `sum(a)` | O(n) | It reads everything |

Do not learn this table by heart. Ask one question: **how many items must be touched or moved?**

You can measure it. This program does each operation on a list of 100,000 numbers and on one ten times longer:

```python run Measure it yourself
import timeit

def ms(stmt, n, times):
    setup = f"from collections import deque; a = list(range({n})); a.append(0); d = deque(a)"
    return min(timeit.repeat(stmt, setup, number=times, repeat=5)) / times * 1000

print(f"{'operation':22}{'n = 100,000':>14}{'n = 1,000,000':>16}")
for name, stmt, times in [("read a[-1]", "a[-1]", 20_000),
                          ("append and pop", "a.append(1); a.pop()", 20_000),
                          ("insert at front", "a.insert(0, 1); a.pop(0)", 20),
                          ("search: -1 in a", "-1 in a", 20),
                          ("deque: both ends", "d.appendleft(1); d.popleft()", 20_000)]:
    print(f"{name:22}{ms(stmt, 100_000, times):>11.5f} ms{ms(stmt, 1_000_000, times):>13.5f} ms")
```

The first two rows and the last stay the same when the list gets ten times longer. The front insert and the search get about ten times slower or more. That is the difference between O(1) and O(n).

## How append stays fast
A list reserves more places than it needs. While there is room, `append` only fills the next place. When the room is used up, Python asks for a larger block and moves the addresses there if needed.

```python run Watch the reserved space grow
import sys
a, last = [], None
for i in range(40):
    size = sys.getsizeof(a)
    if size != last:
        print(f"length {len(a):2}: room for {(size - sys.getsizeof([])) // 8} items")
        last = size
    a.append(i)
```

The growing steps get larger, so they happen less and less often. One append may be slow, but the average stays O(1). This is called **amortised** O(1).

@say If they ask "Is append O(1)?"
"Amortised O(1). Now and then the list needs a larger block, and that single append is O(n). But the block grows in proportion to the list, so n appends cost O(n) together."
@end

## Remove from the front: use a deque
A queue takes items from the front. With `list.pop(0)` each removal moves everything else, so emptying the list costs O(n²).

```python run Queue with a deque
from collections import deque
q = deque([1, 2, 3])      # adds and removes at both ends in O(1)
q.append(4)
print(q.popleft(), list(q))
```

## Two names, one list
`b = a` does not copy. It puts a second name on the same list.

```python run The most common surprise
a = [1, 2, 3]
b = a            # same list
c = a[:]         # a real copy, also a.copy() or list(a)
b.append(99)
print("a:", a)
print("c:", c)
```

The same thing happens when you pass a list to a function. The function gets the same list, not a copy. This is what makes "change it in place" possible:

```python run Change the list, or only the name?
def works(nums):
    nums[:] = [x * 2 for x in nums]    # new content in the SAME list

def fails(nums):
    nums = [x * 2 for x in nums]       # a new list with a local name

a = [1, 2]
works(a)
print("works:", a)

b = [1, 2]
fails(b)
print("fails:", b)
```

@trick nums[:] = ... changes the caller's list
When the question says "in place", `nums = ...` fails silently, because it only moves your local name. Write `nums[:] = ...`, or change single items.
@end

## The 2D list trap
```python run Never build a grid like this
bad = [[0] * 3] * 2          # the same row, twice
bad[0][0] = 7
print("bad: ", bad)

good = [[0] * 3 for _ in range(2)]
good[0][0] = 7
print("good:", good)
```

`[[0] * 3] * 2` puts the address of **one** row in the list two times. The loop version builds a new row each time. `[0] * 3` itself is safe, because numbers cannot be changed.

A shallow copy has the same problem. `grid[:]` copies the outer list but shares the rows. Use `[row[:] for row in grid]`, or `copy.deepcopy(grid)`.

## Do not remove items while you loop
```python run The loop skips items
a = [2, 4, 6, 7]
for x in a:
    if x % 2 == 0:
        a.remove(x)
print("wrong:", a)

a = [2, 4, 6, 7]
a[:] = [x for x in a if x % 2]
print("right:", a)
```

After 2 is removed, 4 moves to index 0, but the loop continues with index 1. So 4 is never checked. Build a new list, or use the [read and write pointers](#two-pointers).

## Check yourself
Open the [code drills](#drills) and do the kinds "Predict" and "Count the cost". They use the ideas from this page.
