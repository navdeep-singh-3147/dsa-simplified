title: In-place tricks
lead: When the question says "O(1) space", the array must do two jobs at once. These six tricks cover almost everything you will be asked.
---
## Why interviewers ask for it
"Can you do it without extra space?" is the most common follow-up. The first solution uses a second list or a dict. The follow-up tests whether you can work inside the list without destroying data that you still need.

@note First ask what they mean
"In place" can mean "change the input" or "use only O(1) extra memory". `nums[:] = nums[-k:] + nums[:-k]` does the first but not the second. Ask, and you show that you know the difference.
@end

## Trick 1: read and write pointers
`read` checks each element. `write` marks the end of the finished part. This is the tool for removing and moving items. [Two pointers](#two-pointers) shows it step by step.

```python run Remove a value in place
def remove_value(nums, bad):
    write = 0
    for x in nums:
        if x != bad:
            nums[write] = x
            write += 1
    return write            # the first `write` items are the answer

a = [3, 2, 2, 3, 5]
k = remove_value(a, 3)
print(k, a[:k])
```

@trick The write pointer never passes the read pointer
So you only overwrite places that you have already read. This is why reading and writing the same list is safe here.
@end

## Trick 2: three reversals
**Task.** Move everything `k` places to the right.

```text Rotate [1, 2, 3, 4, 5, 6, 7] by 3
reverse all           [7, 6, 5, 4, 3, 2, 1]     the right groups, but each one backwards
reverse the first 3   [5, 6, 7, 4, 3, 2, 1]
reverse the rest      [5, 6, 7, 1, 2, 3, 4]     done
```

@ladder rotate

**Watch the best solution run:**

@trace rotate.py | Rotate Array
ptr nums: l, r
hide: parts, n
run: rotate([1, 2, 3, 4, 5, 6, 7], 3) | Normal case
run: rotate([1, 2, 3], 5) | k is larger than the list
---
def rotate(nums, k):
    n = len(nums)
    k %= n                              #: Rotating by {k_} in a list of {n} is the same as rotating by {k}.
    parts = [(0, n - 1), (0, k - 1), (k, n - 1)]
    for l, r in parts:
        while l < r:                    #: Still to reverse: index {l} to index {r}. || This part is finished: `l` and `r` have met.
            nums[l], nums[r] = nums[r], nums[l]   #: Swap index {l} and index {r}.
            l += 1
            r -= 1
@end

@trick k %= n comes first
`k` can be larger than the list. Without this line you get an index error or a wrong result. With an empty list, `% 0` fails, so return early if the list can be empty.
@end

The same idea reverses the **words** of a sentence: reverse everything, then reverse each word.

## Trick 3: the array is its own table
**Clue.** Values go from 1 to n, or you look for a missing number.

**Task.** Return the smallest positive whole number that is not in the list.

@ladder first_missing_positive

**Watch the best solution run:**

@trace first_missing_positive.py | First Missing Positive
ptr nums: i
hide: n, home
run: first_missing_positive([3, 4, -1, 1]) | Normal case
run: first_missing_positive([2, 1, 3]) | Nothing missing
run: first_missing_positive([1, 1]) | Duplicates
---
def first_missing_positive(nums):
    n = len(nums)                               #: With {n} numbers, the answer is between 1 and {n + 1}.
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:   #: {nums[i]} belongs at index {nums[i] - 1}, and it is not there yet. || {nums[i]} stays, because {"it is outside 1 to " + str(n) if not 1 <= nums[i] <= n else "it is at home" if nums[i] == i + 1 else "its home already holds the same value"}.
            home = nums[i] - 1
            nums[i], nums[home] = nums[home], nums[i]   #: Swap. Now {nums[home]} is at index {home}, its home.
    for i in range(n):
        if nums[i] != i + 1:                    #: Index {i} should hold {i + 1}, but it holds {nums[i]}. So {i + 1} is missing. || Index {i} holds {i + 1}, as it should.
            return i + 1
    return n + 1                                #: 1 to {n} are all there, so the answer is {n + 1}.
@end

**A simpler variation:** mark instead of swap. If all values are from 1 to n, make the number at index `v - 1` negative to say "v was seen":

```python run Find all numbers from 1 to n that are missing
def missing(nums):
    for v in nums:
        i = abs(v) - 1              # abs: it may already be marked
        nums[i] = -abs(nums[i])     # the minus sign is the mark
    return [i + 1 for i, v in enumerate(nums) if v > 0]

print(missing([4, 3, 2, 7, 8, 2, 3, 1]))
```

@trick The sign can store one yes or no
If all numbers are positive, the minus sign is a free place for a mark. Always read with `abs()`.
@end

## Trick 4: cancel opposite votes
**Task.** One value fills more than half of the list. Find it with O(1) space.

@ladder majority

**Watch the best solution run:**

@trace majority.py | Majority Element (Boyer-Moore)
ptr nums: i
tab: i; x; candidate; votes
run: majority([2, 2, 1, 1, 1, 2, 2]) | Normal case
run: majority([1, 2, 2]) | The first candidate loses
---
def majority(nums):
    candidate, votes = None, 0
    for i, x in enumerate(nums):
        if votes == 0:                  #: No votes left, so {x} becomes the new candidate. || The candidate is {candidate} with {votes} vote(s).
            candidate = x
        if x == candidate:
            votes += 1                  #:* {x} supports the candidate: {votes} vote(s).
        else:
            votes -= 1                  #:* {x} is different and cancels one vote: {votes} left.
    return candidate                    #: {candidate} is left. If the question does not promise a majority, count it in a second pass.
@end

## Trick 5: pairs vanish with XOR
**Task.** Every number appears twice, except one. Find it.

XOR, written `^`, compares bits. You need only two facts: `x ^ x = 0` and `x ^ 0 = x`. The order does not matter, so all pairs vanish and the single number stays.

```python run Single number
from functools import reduce
from operator import xor
print(reduce(xor, [4, 1, 2, 1, 2]))

nums = [3, 0, 1]                                    # one number of 0..3 is missing
print(reduce(xor, nums) ^ reduce(xor, range(4)))    # with XOR
print(3 * 4 // 2 - sum(nums))                       # with the sum formula
```

This is the only bit trick you need for this topic.

## Trick 6: work from the end
If the free space or the known part is at the end, start there. You have seen it in [Merge Sorted Array](#two-pointers). It is also the key to Next Permutation: the part at the end that only falls is already as large as possible, so the change must happen just before it.

```text Next permutation of [1, 3, 5, 4, 2]
from the right, 2 4 5 only grows      -> the 3 before it is the one to change
the last number larger than 3 is 4    -> swap: [1, 4, 5, 3, 2]
reverse the part after it             -> [1, 4, 2, 3, 5]
```

## Go deeper: a duplicate without space and without changes
**Task.** n + 1 numbers from 1 to n, and exactly one value repeats. You may not change the list, and you have O(1) space. So sorting, marking and sets are all forbidden.

**The key idea:** read each number as an arrow. From index `i`, go to index `nums[i]`.

```text [1, 3, 4, 2, 2] as arrows
index:   0 -> 1 -> 3 -> 2 -> 4
                        ^    |
                        +----+      both 3 and 4 point to 2: the duplicate
```

The duplicate value has two arrows pointing to it, so the path runs into a circle. The entrance of the circle is the duplicate.

@ladder find_duplicate

**Watch the best solution run:**

@trace find_duplicate.py | Slow and fast pointer
ptr nums: slow, fast
run: find_duplicate([1, 3, 4, 2, 2]) | Normal case
run: find_duplicate([3, 1, 3, 4, 2]) | Another circle
---
def find_duplicate(nums):
    slow = fast = 0                  #: Both start at index 0.
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]      #: `slow` made one step to index {slow}, `fast` made two steps to index {fast}.
        if slow == fast:             #: They have met inside the circle, at index {slow}. || Not at the same place yet.
            break
    slow = 0                         #: Second part: `slow` starts again at 0. Now both make single steps.
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]            #: `slow` is at index {slow}, `fast` at index {fast}.
    return slow                      #: They meet at the entrance of the circle: {slow} is the duplicate.
@end

**Why do they meet at the entrance?** Say the entrance is `a` steps from the start, and they first met `b` steps after it. The fast pointer walked twice as far as the slow one, and the difference is some full rounds of the circle. So `a + b` is a number of full rounds. If you walk `a` more steps from the meeting point, you have `b + a` steps after the entrance, which is the entrance again. The new pointer from the start also needs `a` steps.

## Go deeper: are you sure nothing is lost?
Before you write into the list, name the rule that protects your data:

| Trick | The rule |
|---|---|
| Read and write | `write` is never ahead of `read` |
| Fill from the back | The free places are always enough for what is left |
| Swap to its home | Each swap puts one number in its final place |
| Mark with a sign | `abs()` always gives the old value back |
| Two states in one number | `% 2` reads the old one, `// 2` the new one |

@trick Swapping never loses anything
If you only swap, the list always holds the same items. So start with swaps when you are unsure. Overwriting is faster to write, but you need one of the rules above.
@end

## Which trick fits?
| Clue | Trick |
|---|---|
| Remove or move items | Read and write pointers |
| Rotate, or reverse words | Three reversals |
| Values from 1 to n, or "missing" | The array as a table |
| "More than half" | Cancel votes |
| "All appear twice except one" | XOR |
| Free space at the end, "next larger" | Work from the end |
| "Do not change the list", values from 1 to n | Slow and fast pointer |

## Practise
{{rotate}} {{move_zeroes}} {{majority}} {{first_missing_positive}} {{next_permutation}} {{find_duplicate}}
