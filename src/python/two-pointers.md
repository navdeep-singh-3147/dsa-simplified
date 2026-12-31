title: Two pointers
lead: Two indexes walk through the array, and each step rules out many pairs at once. It is the standard way to get O(1) space.
---
## The idea
You have a sorted price list and want two items that cost 10 together. Put one finger on the cheapest and one on the most expensive.

- The sum is too small: the cheapest item needs a larger partner, but it already has the largest. So it can never work. Move the left finger.
- The sum is too large: the most expensive item already has the smallest partner. Move the right finger.

Each step removes one item **with all its pairs**. That is why n steps are enough instead of n² pairs.

## Three shapes
| Shape | Pointers | Used for |
|---|---|---|
| **From both ends** | `l` →, ← `r` | pairs in a sorted list, container, palindromes, reversing |
| **Read and write** | both move right, `write` is behind | removing or moving items in place |
| **Two lists** | one pointer in each | merging sorted lists |

```python Template for each shape
# from both ends
l, r = 0, len(nums) - 1
while l < r:
    if too_small(nums[l], nums[r]):
        l += 1
    else:
        r -= 1

# read and write
write = 0
for read in range(len(nums)):
    if keep(nums[read]):
        nums[write] = nums[read]
        write += 1

# two lists
i = j = 0
while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        i += 1
    else:
        j += 1
```

@trick l < r or l <= r?
Use `l < r` when you need two different elements. Use `l <= r` when a single element in the middle still needs work, as in binary search or Sort Colors.
@end

## Worked example 1: Two Sum in a sorted list
**Task.** The list is sorted. Return the positions of the two numbers that add up to `target`.

@ladder two_sum_sorted

**Watch the best solution run:**

@trace two_sum_sorted.py | Two Sum, sorted
ptr nums: l, r
win nums: l .. r
hide: target
tab: l; r; nums[l]; nums[r]; sum=s
run: two_sum_sorted([1, 3, 4, 6, 8, 11], 10) | Normal case
run: two_sum_sorted([-3, 0, 2, 5], -1) | Negative numbers
run: two_sum_sorted([1, 2, 3], 9) | No answer
---
def two_sum_sorted(nums, target):
    l, r = 0, len(nums) - 1         #: `l` starts at the smallest number, `r` at the largest.
    while l < r:
        s = nums[l] + nums[r]       #:* {nums[l]} + {nums[r]} = {s}. The target is {target}.
        if s == target:             #: Equal to the target. Found. || Not equal.
            return [l, r]
        if s < target:              #: {s} is too small. {nums[l]} already has the largest partner, so drop it: move `l`. || {s} is too large. {nums[r]} already has the smallest partner, so drop it: move `r`.
            l += 1
        else:
            r -= 1
    return []                       #: The pointers have met. No pair adds up to {target}.
@end

## Worked example 2: Container With Most Water
**Task.** Choose two walls that hold the most water. Area = shorter wall × distance.

@ladder max_area

**Watch the best solution run:**

@trace max_area.py | Container With Most Water
ptr h: l, r
win h: l .. r
tab: l; r; shorter wall=min(h[l], h[r]); width=r - l; area; best
run: max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) | Normal case
run: max_area([4, 4]) | Two walls
---
def max_area(h):
    l, r, best = 0, len(h) - 1, 0           #: Start with the widest pair.
    while l < r:
        area = min(h[l], h[r]) * (r - l)
        best = max(best, area)              #:* Shorter wall {min(h[l], h[r])} × width {r - l} = {area}. The best is now {best}.
        if h[l] < h[r]:                     #: The left wall is shorter ({h[l]} < {h[r]}), so it is the limit. Move `l`. || The right wall is not taller ({h[r]} ≤ {h[l]}). Move `r`.
            l += 1
        else:
            r -= 1
    return best                             #: The pointers have met.
@end

## Worked example 3: 3Sum
**Task.** Find all different triples that add up to 0.

The difficult part is duplicates. After sorting, equal values are neighbours, so the best solution skips them in two places.

@ladder three_sum

**Watch the best solution run:**

@trace three_sum.py | 3Sum
ptr nums: i, l, r
hide: nums_
run: three_sum([-1, 0, 1, 2, -1, -4]) | Normal case
run: three_sum([-2, 0, 0, 2, 2]) | Many duplicates
run: three_sum([1, 2, 3]) | All positive
---
def three_sum(nums):
    nums.sort()                                #: Sort first: {nums}
    out = []
    for i in range(len(nums) - 2):
        if nums[i] > 0:                        #: {nums[i]} is positive, and no later number is smaller. No sum can be 0. Stop. || Fix {nums[i]} at index {i}. The other two must add up to {-nums[i]}.
            break
        if i > 0 and nums[i] == nums[i - 1]:   #: {nums[i]} is the same first number as before. It would give the same triples. Skip it. || This first number is new.
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]    #: {nums[i]} + {nums[l]} + {nums[r]} = {s}
            if s < 0:
                l += 1                         #: Too small, so move `l`.
            elif s > 0:
                r -= 1                         #: Too large, so move `r`.
            else:
                out.append([nums[i], nums[l], nums[r]])   #: Zero. Save the triple.
                l += 1
                r -= 1                         #: Move both. One alone would only change the sum away from 0.
                while l < r and nums[l] == nums[l - 1]:   #: {nums[l]} is the same second number again. Skip it. || No repeated second number.
                    l += 1
    return out                                 #: All first numbers are done.
@end

@trick Compare with the number before, not after
Write `nums[i] == nums[i - 1]` to skip. With `nums[i] == nums[i + 1]` you skip the **first** of two equal numbers, and lose triples such as `[-1, -1, 2]`.
@end

## Worked example 4: Move Zeroes
**Task.** Move all zeroes to the end, in place, and keep the order of the rest.

Here both pointers go right. `read` looks at each number. `write` marks where the next non-zero belongs.

@ladder move_zeroes

**Watch the best solution run:**

@trace move_zeroes.py | Move Zeroes
ptr nums: write, read
tab: read; write; nums before=nums_; nums after=nums
run: move_zeroes([0, 1, 0, 3, 12]) | Normal case
run: move_zeroes([4, 5]) | No zeroes
run: move_zeroes([0, 0]) | Only zeroes
---
def move_zeroes(nums):
    write = 0                               #: The next non-zero number goes to index 0.
    for read in range(len(nums)):
        if nums[read] != 0:                 #: `read` is at {nums[read]}, not zero. It belongs at index {write}. || `read` is at a 0. Leave it, only `read` moves on.
            nums[write], nums[read] = nums[read], nums[write]   #:* Swap index {write} and index {read}.
            write += 1                      #: Everything before index {write} is finished.
@end

**The rule of the loop:** all numbers before `write` are finished, and everything between `write` and `read` is a zero.

## Worked example 5: Merge into the free space
**Task.** `a` has free places at the end. Merge the sorted `b` into it.

@ladder merge_sorted

**Watch the best solution run:**

@trace merge_sorted.py | Merge Sorted Array
ptr a: i, k
ptr b: j
hide: m, n
run: merge([1, 3, 5, 0, 0, 0], 3, [2, 5, 6], 3) | Normal case
run: merge([4, 5, 0, 0], 2, [1, 2], 2) | All of b is smaller
---
def merge(a, m, b, n):
    i, j, k = m - 1, n - 1, m + n - 1       #: `i` and `j` are at the largest numbers of each list. `k` is the last free place.
    while j >= 0:                           #: `b` still has numbers. || `b` is used up. What is left of `a` is already in place.
        if i >= 0 and a[i] > b[j]:          #: {a[i]} from `a` is larger than {b[j]}. || {b[j]} from `b` goes next: `a` has nothing larger left.
            a[k] = a[i]                     #: Write {a[k]} at index {k}.
            i -= 1
        else:
            a[k] = b[j]                     #: Write {a[k]} at index {k}.
            j -= 1
        k -= 1
@end

@trick Free space at the end means: work from the end
The same idea helps whenever writing from the front would destroy data. Examples are merging in place and replacing one item by two.
@end

## Common mistakes
- **Two pointers from both ends on an unsorted list.** For pair sums the argument "too small, so move `l`" needs sorted data.
- **No pointer moves.** If a branch forgets `l += 1` or `r -= 1`, the loop never ends. Check every branch.
- **Moving `i` after a swap with the right end** in [Sort Colors](#problems). The number that came from the right has not been checked yet.

## Go deeper
### Why no pair is missed
People often ask: "How do you know that you did not skip the right pair?" Look at all pairs as a table for `[1, 3, 6, 8]` with target 9:

```text Rows are l, columns are r. Each step removes a whole row or column
        r=3(8)  r=2(6)  r=1(3)
l=0(1)    9       7       4       1 + 8 = 9   found
```

With target 11, `1 + 8 = 9` is too small. All other sums in the row of 1 are even smaller, so the whole row goes. With a sum that is too large, the whole column goes. You never remove a pair that could be right.

### From 3Sum to kSum
For four numbers, fix two and use two pointers for the rest: O(n³). In general, kSum costs O(n^(k−1)). One recursive function covers all of them:

```python run Any number of summands
def k_sum(nums, target, k):
    nums = sorted(nums)

    def go(start, target, k):
        if k == 2:
            out, l, r = [], start, len(nums) - 1
            while l < r:
                s = nums[l] + nums[r]
                if s < target or (l > start and nums[l] == nums[l - 1]):
                    l += 1
                elif s > target:
                    r -= 1
                else:
                    out.append([nums[l], nums[r]])
                    l += 1
                    r -= 1
            return out
        out = []
        for i in range(start, len(nums) - k + 1):
            if i > start and nums[i] == nums[i - 1]:
                continue
            for rest in go(i + 1, target - nums[i], k - 1):
                out.append([nums[i]] + rest)
        return out

    return go(0, target, k)

print(k_sum([1, 0, -1, 0, -2, 2], 0, 4))
```

### Closest instead of exact
**Task.** Find the sum of three numbers that is closest to the target. There is no exact hit to wait for, so you keep the best sum so far.

@ladder three_closest

@dry three_closest

### Count pairs with one step
With sorted numbers, one comparison can count many pairs at once:

```python run How many pairs have a sum below the limit?
def pairs_below(nums, limit):
    nums = sorted(nums)
    l, r, count = 0, len(nums) - 1, 0
    while l < r:
        if nums[l] + nums[r] < limit:
            count += r - l          # l works with every index up to r
            l += 1
        else:
            r -= 1
    return count

print(pairs_below([3, 1, 4, 2], 6))
```

### Slow and fast
Two pointers can also run at different speeds. The fast one moves two steps, the slow one moves one. If there is a circle, they must meet, because the distance shrinks by one each round. [In-place tricks](#in-place) uses this to find a duplicate, and linked lists use it to find the middle.

## Practise
{{two_sum_sorted}} {{max_area}} {{three_sum}} {{move_zeroes}} {{merge_sorted}} {{remove_duplicates}} {{sort_colors}} {{trap}} {{three_closest}}
