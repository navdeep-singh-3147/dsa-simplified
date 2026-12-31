title: Sorting algorithms
lead: You will use Python's sort in real work. But interviewers ask how sorting works, and its ideas, splitting, joining and choosing a pivot, solve many other problems.
---
## What you have to know
| Algorithm | Average time | Worst time | Extra space | Stable | Remember it as |
|---|---|---|---|---|---|
| **Insertion sort** | O(n²) | O(n²) | O(1) | yes | Sorting playing cards in your hand |
| **Merge sort** | O(n log n) | O(n log n) | O(n) | yes | Split, sort both halves, join |
| **Quicksort** | O(n log n) | O(n²) | O(log n) | no | Smaller left, larger right |
| **Heap sort** | O(n log n) | O(n log n) | O(1) | no | Take the largest again and again |
| **Counting sort** | O(n + r) | O(n + r) | O(r) | can be | Count each value, r is the range |
| **Python's sort** | O(n log n) | O(n log n) | O(n) | yes | Finds sorted parts and joins them |

**Stable** means that equal items keep their order. It matters when you sort twice, for example by name and then by score.

## Insertion sort: small or nearly sorted lists
Take the next number and move it left until it fits.

@trace insertion_sort.py | Insertion Sort
ptr nums: i, hole=j + 1
hide: n
run: insertion_sort([5, 2, 4, 1]) | Normal case
run: insertion_sort([1, 2, 3]) | Already sorted
---
def insertion_sort(nums):
    for i in range(1, len(nums)):
        x, j = nums[i], i - 1                 #: Take {x} out. Everything before index {i} is sorted.
        while j >= 0 and nums[j] > x:         #: {nums[j]} is larger than {x}. Move it one place right. || {x} has found its place at index {j + 1}.
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = x                       #: Put {x} at index {j + 1}: {nums}
    return nums                               #: Sorted.
@end

On a sorted list the inner loop never runs, so it is O(n). For very short lists it is the fastest of all. That is why real sort functions use it for small parts.

## Merge sort: split and join
@pic mergesort

**The key step is joining two sorted lists.** Compare the two front numbers, take the smaller, repeat:

@trace merge_two.py | Join two sorted lists
ptr a: i
ptr b: j
tab: a[i]=a[i] if i < len(a) else '-'; b[j]=b[j] if j < len(b) else '-'; out
run: merge([2, 5, 9], [1, 6]) | Normal case
run: merge([1, 2], [3, 4]) | All of a first
---
def merge(a, b):
    out, i, j = [], 0, 0                #: Start at the front of both lists.
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:                #:* {a[i]} ≤ {b[j]}: take {a[i]} from `a`. || {b[j]} < {a[i]}: take {b[j]} from `b`.
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    return out + a[i:] + b[j:]          #: One list is empty. Add the rest of the other.
@end

All ways to write a sort yourself, from simple to safe:

@ladder sort_array

@dry sort_array

@trick Joining appears everywhere
The merge step also solves Merge Sorted Array, the intersection of two sorted lists, and counting pairs that are in the wrong order. Large files that do not fit into memory are sorted like this too: sort parts, then join them.
@end

### Count pairs in the wrong order
An **inversion** is a pair where a larger number stands before a smaller one. It measures how unsorted a list is. While you join, every time you take from the right list, all numbers left in the left list are larger:

```python run Inversions in O(n log n)
def count(nums):
    if len(nums) <= 1:
        return nums, 0
    mid = len(nums) // 2
    a, x = count(nums[:mid])
    b, y = count(nums[mid:])
    out, i, j, pairs = [], 0, 0, x + y
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
            pairs += len(a) - i        # all of these are larger than b[j]
    return out + a[i:] + b[j:], pairs

print(count([3, 1, 2])[1], count([4, 3, 2, 1])[1])
```

## Quicksort: split by value
Choose a **pivot**. Put smaller numbers on the left and the others on the right. The pivot is now in its final place. Repeat for both sides.

@trace partition.py | One split around the pivot
ptr nums: small, i
hide: hi
run: partition([4, 7, 1, 8, 2, 5], 0, 5) | Pivot 5
run: partition([1, 2, 3], 0, 2) | Already sorted
---
def partition(nums, lo, hi):
    pivot = nums[hi]                 #: The pivot is the last number, {nums[hi]}.
    small = lo                       #: `small` is the next place for a number smaller than the pivot.
    for i in range(lo, hi):
        if nums[i] < pivot:          #: {nums[i]} < {pivot}: it belongs on the left. || {nums[i]} is not smaller than {pivot}. Leave it.
            nums[small], nums[i] = nums[i], nums[small]
            small += 1               #: Swapped: {nums}
    nums[small], nums[hi] = nums[hi], nums[small]   #: Put the pivot between the two parts: {nums}
    return small                     #: Index {small} is the final place of {pivot}.
@end

```python run Quicksort in place
import random

def quicksort(nums, lo=0, hi=None):
    hi = len(nums) - 1 if hi is None else hi
    if lo >= hi:
        return
    p = random.randint(lo, hi)                   # random pivot
    nums[p], nums[hi] = nums[hi], nums[p]
    pivot, small = nums[hi], lo
    for i in range(lo, hi):
        if nums[i] < pivot:
            nums[small], nums[i] = nums[i], nums[small]
            small += 1
    nums[small], nums[hi] = nums[hi], nums[small]
    quicksort(nums, lo, small - 1)
    quicksort(nums, small + 1, hi)

a = [4, 7, 1, 8, 2, 5]
quicksort(a)
print(a)
```

@trick Say "random pivot"
If you always take the last number, a sorted list gives the worst case: one side is empty each time, O(n²). With a random pivot no fixed input is bad. With many equal numbers, split into three parts: smaller, equal, larger.
@end

## Quickselect: only the k-th largest
You do not need the whole order. After one split you know in which part the answer lies, so continue only there.

@ladder kth_largest

@dry kth_largest

## Counting sort: no comparisons
If the values come from a small range, count them. [Sort first](#sort-first) shows the code. The same idea with counts as indexes solves Top K Frequent.

**Why can no comparison sort be faster than O(n log n)?** There are n! possible orders. Each comparison has two results, so it can rule out at best half of them. You need about log₂(n!) comparisons, and that grows like n log n. Counting sort escapes, because it does not compare.

## Which one do you name?
| Situation | Answer |
|---|---|
| "Just sort it" | `sorted(nums)`, O(n log n), stable |
| "You may not use sort" | Merge sort, because it has no bad case |
| "O(1) extra space" | Heap sort, or quicksort with the call stack named |
| "Nearly sorted" | Insertion sort, or Python's sort, which uses sorted parts |
| "Values from 0 to 100" | Counting sort, O(n) |
| "Only the top k" | Heap of size k, or quickselect |
| "Does not fit into memory" | Sort parts, then join them |

## Practise
{{sort_array}} {{kth_largest}} {{top_k_frequent}} {{sort_colors}} {{merge_sorted}}
