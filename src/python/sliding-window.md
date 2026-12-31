title: Sliding window
lead: Keep a stretch of neighbouring elements and move its two ends, so that you never add up the same numbers again.
---
## The idea
You want the best 7-day total of your sales. After you have added days 1 to 7, days 2 to 8 share six of them. So do not start again: **add day 8, subtract day 1**.

```text One enters, one leaves (window of 3)
[4, 2, 5], 1, 3      sum = 11
 4, [2, 5, 1], 3     sum = 11 + 1 - 4 = 8
 4, 2, [5, 1, 3]     sum =  8 + 3 - 2 = 9
```

## When to use it
- The question asks about a **subarray**: elements next to each other.
- It says **longest**, **shortest** or **of size k**.
- There is a rule such as "sum at least 7" or "at most 2 zeroes".
- **Growing and shrinking have a clear effect.** For sums, this means that all numbers are positive.

@trick Check for negative numbers first
With a negative number, adding an element can make the sum smaller. Then "too large, so shrink" is no longer true, and the window gives wrong answers. Use [prefix sums](#prefix-sums).
@end

## Two kinds
### Fixed size
```python run The best average of k days
def max_average(nums, k):
    window = sum(nums[:k])               # the first window
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]  # nums[i] enters, nums[i - k] leaves
        best = max(best, window)
    return best / k

print(max_average([1, 12, -5, -6, 50, 3], 4))
```

A fixed window works with negative numbers too, because its size never depends on the sum.

### Changing size
```python Template: every window problem has these four parts
left = 0
state = ...                       # sum, number of zeroes, counts ...
for right, x in enumerate(nums):
    ...                           # 1. x enters: update the state
    while ...:                    # 2. is the window too large, or good enough?
        ...                       # 3. nums[left] leaves: update the state
        left += 1
    ...                           # 4. record the answer (for "longest")
```

@trick Longest: record after the loop. Shortest: record inside it
For the **longest** window, you shrink until the rule holds again, and then record. For the **shortest**, the rule holds while you shrink, so record **before** each removal, inside the `while`.
@end

## Worked example 1: the shortest window
**Task.** All numbers are positive. Find the length of the shortest subarray with a sum of at least `target`.

@ladder min_subarray_len

**Watch the best solution run:**

@trace min_subarray_len.py | Minimum Size Subarray Sum
ptr nums: left, right
win nums: left .. right
hide: target
tab: left=left_; right; total=total_; length=right - left_ + 1; best
run: min_subarray_len(7, [2, 3, 1, 2, 4, 3]) | Normal case
run: min_subarray_len(4, [1, 4, 4]) | One element is enough
run: min_subarray_len(10, [1, 2, 3]) | Never large enough
---
def min_subarray_len(target, nums):
    left = total = 0                            #: The window is empty and its sum is 0.
    best = float('inf')
    for right, x in enumerate(nums):
        total += x                              #: {x} enters. The sum is {total}.
        while total >= target:                  #: {total} ≥ {target}: large enough. Try to make it shorter. || {total} < {target}: too small, so grow.
            best = min(best, right - left + 1)  #:* The window from {left} to {right} has the length {right - left + 1}. The best is {best}.
            total -= nums[left]                 #: {nums[left]} leaves. The sum is {total}.
            left += 1
    return 0 if best == float('inf') else best  #: If `best` never changed, there is no such subarray, and the answer is 0.
@end

## Worked example 2: the longest window
**Task.** The list holds 0s and 1s. You may flip at most `k` zeroes. Find the longest run of ones.

**Say it in another way:** find the longest window that contains at most `k` zeroes. Now it is a plain window problem, and nothing has to be flipped.

@ladder longest_ones

**Watch the best solution run:**

@trace longest_ones.py | Longest run of 1s with k flips
ptr nums: left, right
win nums: left .. right
hide: k
tab: left; right; zeros; length=right - left + 1; best
run: longest_ones([1, 1, 0, 0, 1, 1, 1, 0, 1], 1) | One flip
run: longest_ones([1, 0, 1], 0) | No flips
run: longest_ones([0, 0], 3) | More flips than zeroes
---
def longest_ones(nums, k):
    left = zeros = best = 0                 #: An empty window with no zeroes.
    for right, x in enumerate(nums):
        if x == 0:                          #: A 0 enters the window. || A 1 enters the window. That is always fine.
            zeros += 1
        while zeros > k:                    #: Zeroes in the window: {zeros}. Allowed: {k}. Too many, so shrink from the left. || Zeroes in the window: {zeros}. Allowed: {k}. The window is fine.
            if nums[left] == 0:
                zeros -= 1                  #: The 0 at index {left} leaves.
            left += 1
        best = max(best, right - left + 1)  #:* The window from {left} to {right} has the length {right - left + 1}. The best is {best}.
    return best                             #: The end of the list.
@end

@trick Turn "change k items" into "a window with at most k bad items"
"Flip k zeroes", "replace k letters" and "allow k failures" are all the same problem. You count the bad items in the window, and you change nothing.
@end

## What goes into the state
| Rule | State | Enters | Leaves |
|---|---|---|---|
| Sum at least or at most s | `total` | `total += x` | `total -= nums[left]` |
| At most k zeroes | `zeros` | `+1` if 0 | `-1` if 0 |
| No repeated value | dict of counts | `cnt[x] += 1` | `cnt[y] -= 1` |
| At most k different values | dict of counts | `cnt[x] += 1` | `-1`, and delete the key at 0 |

```python run At most k different values
from collections import defaultdict

def longest_k_distinct(nums, k):
    cnt, left, best = defaultdict(int), 0, 0
    for right, x in enumerate(nums):
        cnt[x] += 1
        while len(cnt) > k:
            y = nums[left]
            cnt[y] -= 1
            if cnt[y] == 0:
                del cnt[y]          # otherwise len(cnt) is wrong
            left += 1
        best = max(best, right - left + 1)
    return best

print(longest_k_distinct([1, 2, 1, 3, 3, 3, 2], 2))
```

@trick "Exactly k" = "at most k" minus "at most k − 1"
A window can count subarrays with **at most** k different values: add `right - left + 1` in each round. It cannot count "exactly k" directly. So compute both and subtract.
@end

## Common mistakes
- **`if` instead of `while` when you shrink.** One removal may not be enough. In `[1, 1, 1, 9]` with target 9, several elements have to go.
- **The length is `right - left`.** Both ends belong to the window, so it is `right - left + 1`.
- **Calling it O(n²)** because of the nested loop. Each element enters once and leaves at most once.
- **Returning infinity** when no window exists.

## In an AI system
The same code appears in real work. "How many of the last messages fit into 8,000 tokens?" is a window that grows from the end. "Did more than 5 of the last 100 requests fail?" is a fixed window over a log.

## Go deeper
### Count subarrays with a window
"How many subarrays follow the rule?" needs one new idea. If the window from `left` to `right` is good, then every shorter one that **ends at `right`** is good too. There are `right - left + 1` of them.

@ladder subarray_product

@dry subarray_product

@trick Count by the right end
Every subarray has exactly one right end. If you count at each `right` how many good ones end there, you count each subarray once.
@end

### Exactly k
A window cannot stop at "exactly k different values", because growing and shrinking can both keep the number the same. So subtract:

```python run Subarrays with exactly k different values
from collections import defaultdict

def at_most(nums, k):
    cnt, left, total = defaultdict(int), 0, 0
    for right, x in enumerate(nums):
        cnt[x] += 1
        while len(cnt) > k:
            y = nums[left]
            cnt[y] -= 1
            if cnt[y] == 0:
                del cnt[y]
            left += 1
        total += right - left + 1
    return total

def exactly(nums, k):
    return at_most(nums, k) - at_most(nums, k - 1)

print(exactly([1, 2, 1, 2, 3], 2))
```

### Worked example 3: the maximum of every window
**Task.** Return the largest number in each window of size k.

A sum is easy to update when one number leaves. A maximum is not: when the largest leaves, who is next?

**The key idea:** when a larger number arrives, all smaller ones before it are useless. They are older, so they leave first, and they are smaller, so they never win.

@ladder window_max

**Watch the best solution run:**

@trace window_max.py | Sliding Window Maximum
ptr nums: i
win nums: max(0, i - k + 1) .. i
hide: k
run: window_max([1, 3, -1, -3, 5, 3], 3) | Normal case
run: window_max([9, 8, 7, 6], 2) | Always falling
---
from collections import deque

def window_max(nums, k):
    q, out = deque(), []
    for i, x in enumerate(nums):
        while q and nums[q[-1]] <= x:       #: Index {q[-1]} holds {nums[q[-1]]}, not larger than {x}. It can never win again, so remove it. || {"The queue is empty" if not q else f"The last one in the queue is {nums[q[-1]]}, larger than {x}. It stays"}.
            q.pop()
        q.append(i)                         #: Add index {i}. The queue holds the positions {list(q)}.
        if q[0] == i - k:                   #: Index {q[0]} has left the window. Remove it from the front. || The front, index {q[0]}, is still inside the window.
            q.popleft()
        if i >= k - 1:
            out.append(nums[q[0]])          #: The window is full. Its largest number is {nums[q[0]]}.
    return out                              #: Every window has its maximum.
@end

### Which rules allow a window?
Use a window only if this is true: **when a window breaks the rule, every larger window around it breaks it too.** Test it in your head:

| Rule | Window? | Why |
|---|---|---|
| Sum ≤ s, positive numbers | yes | Adding makes the sum larger |
| Sum ≤ s, with negative numbers | no | A later negative number can repair it |
| At most k different values | yes | Adding never lowers the number of values |
| Average ≥ a | no | A later large number can raise it again |
| Largest − smallest ≤ d | yes | The distance only grows |

## Practise
{{min_subarray_len}} {{longest_ones}} {{max_average}} {{window_max}} {{subarray_product}}
