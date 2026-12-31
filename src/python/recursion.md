title: Recursion, step by step
lead: A function that calls itself on a smaller input. You need it for merge sort now, and for trees, graphs, backtracking and dynamic programming later.
---
## The idea
You stand in a long queue and want to know your position. You ask the person in front: "What is your position?" They ask the next one. The first person says "1". Then the answers come back, and each adds 1.

A recursive function has exactly these two parts:

1. **Base case:** an input so small that you know the answer. The first person in the queue.
2. **Smaller step:** call yourself with a smaller input, and use the result.

```python run Sum of a list
def total(nums):
    if not nums:                         # base case
        return 0
    return nums[0] + total(nums[1:])     # smaller step

print(total([4, 7, 1]))
```

## What the computer does
Each call waits until the call inside it has finished. The waiting calls lie on the **call stack**, like a pile of plates. The last one on top is finished first.

```python run Watch the calls open and close
def total(nums, depth=0):
    pad = "    " * depth
    print(f"{pad}total({nums}) starts")
    if not nums:
        print(f"{pad}returns 0   <- base case")
        return 0
    result = nums[0] + total(nums[1:], depth + 1)
    print(f"{pad}returns {nums[0]} + ... = {result}")
    return result

total([4, 7, 1])
```

Read the output from top to bottom. The calls go down until the base case, then the results come back up.

@trick Trust the smaller call
Do not follow every call in your head. Assume that `total(nums[1:])` returns the right sum, and only check: is my step right, and does the input get smaller? This is how you write recursion in an interview.
@end

## Three questions that write the function
| Question | For `total` |
|---|---|
| What is the smallest input, and its answer? | The empty list, 0 |
| How do I make the input smaller? | Leave out the first number |
| How do I build my answer from the smaller one? | Add the first number |

**Another example.** Reverse a list in place from both ends:

```python run Two pointers as recursion
def reverse(a, l, r):
    if l >= r:                       # 0 or 1 items: nothing to do
        return
    a[l], a[r] = a[r], a[l]
    reverse(a, l + 1, r - 1)         # the inside

a = [1, 2, 3, 4, 5]
reverse(a, 0, len(a) - 1)
print(a)
```

## Before or after the call?
Code before the recursive call runs on the way **down**. Code after it runs on the way **up**.

```python run Same function, two places
def show(n):
    if n == 0:
        return
    print("down", n)
    show(n - 1)
    print("up  ", n)

show(3)
```

This small difference gives you the orders in which a tree can be visited.

## Two calls: the tree of calls
The Fibonacci numbers are 0, 1, 1, 2, 3, 5, 8. Each is the sum of the two before.

```python run Count how often each input is calculated
from collections import Counter
calls = Counter()

def fib(n):
    calls[n] += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(10), "with", sum(calls.values()), "calls")
print("fib(2) was calculated", calls[2], "times")
```

Two calls in each call almost double the work with each step. For n = 40 that is more than 300 million calls. But there are only 41 different inputs.

@pic fib

### Remember results
Store each result the first time. This is called **memoisation**, and it is the start of dynamic programming.

```python run From millions of calls to 41
from functools import lru_cache

@lru_cache(maxsize=None)             # a dict: input -> result
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(40), fib.cache_info())
```

@trick Same input twice? Add a cache
Write the plain recursion first. If the same input appears again, put `@lru_cache(maxsize=None)` above it. Arguments must be hashable, so pass indexes and not lists.
@end

## Try all choices
Recursion can also go through every selection. For each number there are two choices: leave it out or take it.

```python run All selections of a list
def subsets(nums):
    out, chosen = [], []

    def go(i):
        if i == len(nums):
            out.append(chosen[:])    # a copy, because chosen changes
            return
        go(i + 1)                    # 1. leave nums[i] out
        chosen.append(nums[i])       # 2. take it
        go(i + 1)
        chosen.pop()                 #    undo, before going back

    go(0)
    return out

print(subsets([1, 2, 3]))
```

"Choose, go on, undo" is the pattern of all backtracking problems. With n numbers there are 2ⁿ selections, so it is only possible for small n.

## What does it cost?
**Time = number of calls × work per call.** **Space = the deepest pile of waiting calls**, plus what each call stores.

| Function | Calls | Work per call | Time | Space |
|---|---|---|---|---|
| Sum with an index | n | O(1) | O(n) | O(n) |
| Sum with `nums[1:]` | n | O(n) copy | O(n²) | O(n²) |
| Binary search | log n | O(1) | O(log n) | O(log n) |
| Merge sort | log n levels | O(n) per level | O(n log n) | O(n) |
| Plain Fibonacci | up to 2ⁿ | O(1) | O(2ⁿ) | O(n) |
| Fibonacci with a cache | n | O(1) | O(n) | O(n) |

@trick Slices in recursion are expensive
`total(nums[1:])` copies the rest in every call. The copies all wait on the stack, so time and space become O(n²). Pass an index instead: `total(nums, i + 1)`.
@end

## The depth limit
Python stops after about 1,000 open calls with a `RecursionError`. A list with 10,000 numbers breaks `total`. You can raise the limit with `sys.setrecursionlimit`, but it is safer to use a loop with your own stack:

```python run Recursion without recursion
def flatten(items):
    """[1, [2, [3]]] -> [1, 2, 3], at any depth"""
    out, stack = [], [items]
    while stack:
        x = stack.pop()
        if isinstance(x, list):
            stack.extend(reversed(x))    # reversed keeps the order
        else:
            out.append(x)
    return out

print(flatten([1, [2, [3, 4]], 5]))
```

@say If they ask "recursion or loop?"
"Recursion is shorter when the data itself is nested, such as trees or JSON. For a plain list I use a loop, because Python has a depth limit and each call costs memory."
@end

## Common mistakes
- **No base case, or one that is never reached.** `if n == 0` fails when you go from 1 to −1.
- **The result is lost.** You wrote `go(i + 1)` where you needed `return go(i + 1)`.
- **Storing a list that changes later.** Use `chosen[:]`.
- **A default list as memory:** `def f(n, memo={})` keeps old results between calls.

## Practise
{{sort_array}} Then open the [code drills](#drills). Under "Predict", "Fix the bug" and "Count the cost" there are drills on recursion.
