title: The idea and two templates
lead: Ask one question, throw away half, repeat. It finds a value in a billion sorted numbers with 30 looks, and it also works on answers that are not in any list.
---
## The idea
You look for a name in a printed phone book. You open it in the middle, see "M", and know at once which half to forget. You never read the pages one by one.

**What you need is not a sorted list. You need a question that tells you which half is safe to drop.** Sorted data is only the most common case.

```text How fast it shrinks
1,000,000 -> 500,000 -> 250,000 -> ... -> 1       about 20 rounds
1,000,000,000 -> ... -> 1                         about 30 rounds
```

## When to use it
- The list is sorted, or sorted and then rotated.
- The question asks for O(log n).
- You look for a border: the first or last position where something becomes true.
- You look for the **smallest value that is enough** or the **largest value that is allowed**.

## Two templates are enough
### Template 1: find an exact value
```python Both ends are still possible
lo, hi = 0, len(nums) - 1
while lo <= hi:                 # at least one candidate left
    mid = (lo + hi) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        lo = mid + 1            # mid is checked, leave it out
    else:
        hi = mid - 1
return -1
```

**The rule of the loop:** if the target exists, it lies between `lo` and `hi`, both included.

### Template 2: find the first "yes"
```python The answers look like: no no no yes yes yes
lo, hi = 0, n                   # n means: there is no yes
while lo < hi:
    mid = (lo + hi) // 2
    if yes(mid):
        hi = mid                # mid may be the first yes, keep it
    else:
        lo = mid + 1            # mid is a no, drop it
return lo
```

**The rule of the loop:** everything before `lo` is a no, and everything from `hi` on is a yes. When they meet, that is the border.

@trick One pair of rules, never mixed
Template 1 is `lo <= hi` with `mid + 1` and `mid - 1`. Template 2 is `lo < hi` with `mid + 1` and `hi = mid`. Most endless loops come from mixing the two.
@end

**Why does template 2 always end?** `mid` is rounded down, so it is always smaller than `hi`. Either `hi` becomes smaller or `lo` becomes larger. The range shrinks in every round.

## Worked example 1: find a value
**Task.** Return the position of `target` in a sorted list, or -1.

@ladder binary_search

**Watch the best solution run:**

@trace binary_search.py | Binary Search
ptr nums: lo, mid, hi
win nums: lo .. hi
hide: target
tab: lo; hi; mid; nums[mid]
run: binary_search([1, 3, 5, 8, 12, 15, 20], 15) | Normal case
run: binary_search([1, 3, 5, 8], 4) | Not in the list
run: binary_search([7], 7) | One number
---
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1       #: The whole list is possible.
    while lo <= hi:                 #: From index {lo} to {hi} is still possible. || `lo` has passed `hi`. Nothing is left.
        mid = (lo + hi) // 2        #:* The middle is index {mid} with the value {nums[mid]}. The target is {target}.
        if nums[mid] == target:     #: Found it. || Not equal.
            return mid
        if nums[mid] < target:      #: {nums[mid]} is too small, so everything up to index {mid} is too small. Drop it. || {nums[mid]} is too large, so everything from index {mid} on is too large. Drop it.
            lo = mid + 1
        else:
            hi = mid - 1
    return -1                       #: The target is not in the list.
@end

## Worked example 2: first and last position
**Task.** The list has duplicates. Return the first and last position of `target`.

@ladder first_last

**Watch the search for the first position:**

@trace first_at_least.py | First position with a value of at least x
ptr nums: lo, mid, hi
hide: x
tab: lo; hi; mid; nums[mid]; enough='yes' if nums[mid] >= x else 'no'
run: first_at_least([5, 7, 7, 8, 8, 10], 8) | First 8
run: first_at_least([5, 7, 7, 8, 8, 10], 9) | First number after the last 8
run: first_at_least([1, 2, 3], 9) | Nothing is large enough
---
def first_at_least(nums, x):
    lo, hi = 0, len(nums)           #: `hi` starts one place after the end. It means "there is none".
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] >= x:          #:* Index {mid} holds {nums[mid]}, which is at least {x}. It may be the first one, so keep it: `hi` = {mid}. || Index {mid} holds {nums[mid]}, which is smaller than {x}. Drop it and all before it.
            hi = mid
        else:
            lo = mid + 1
    return lo                       #: `lo` and `hi` have met at index {lo}.
@end

The last 8 is one place before the first number that is at least 9.

@trick Python has this built in
`bisect_left(a, x)` is exactly `first_at_least`. `bisect_right(a, x)` gives the place after the last `x`. So `bisect_right - bisect_left` counts how often `x` occurs, in O(log n). The page [bisect](#bisect) shows more uses.
@end

## Worked example 3: where does it belong?
**Task.** Return the position of `target`. If it is missing, return the place where it would go.

Both cases ask the same: the first position with a number that is at least `target`. So template 2 solves them without a special case.

@ladder search_insert

@dry search_insert

## Common mistakes
- **`lo = mid` with normal rounding.** Endless loop.
- **Searching an unsorted list.** Sort first and say what it costs. For a single search, a plain loop is cheaper than sorting.
- **Forgetting "none".** In template 2 the result can be `len(nums)`. Check it before you read `nums[lo]`.
- **Copying slices.** `search(nums[mid:])` copies half of the list each time, which makes it O(n).

## Practise
{{binary_search}} {{search_insert}} {{first_last}} {{search_matrix}}
