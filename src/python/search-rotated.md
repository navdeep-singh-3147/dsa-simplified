title: Rotated lists and peaks
lead: The list is not fully sorted, and binary search still works. You only need a comparison that tells you which half is safe to drop.
---
## The idea
In a normal binary search you compare the middle with the target. Here you first compare the middle with **another number in the list**: an end or a neighbour. That comparison shows you the shape of the list, and the shape tells you which half to keep.

| The list | Compare the middle with | What you learn |
|---|---|---|
| Sorted, then rotated | the left end | Which half is sorted |
| Rotated, find the minimum | the right end | On which side the drop is |
| Rises, then falls | the right neighbour | If you walk uphill or downhill |

## Worked example 1: find a value in a rotated list
**Task.** `[4, 5, 6, 7, 0, 1, 2]` was sorted and then rotated. Find `target` in O(log n).

@ladder search_rotated

**Watch the best solution run:**

@trace search_rotated.py | Search in a rotated list
ptr nums: lo, mid, hi
win nums: lo .. hi
hide: target
run: search_rotated([4, 5, 6, 7, 0, 1, 2], 0) | Normal case
run: search_rotated([5, 1, 3], 5) | Target at the start
---
def search_rotated(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2                       #: The middle is index {mid} with the value {nums[mid]}. The target is {target}.
        if nums[mid] == target:
            return mid                             #: Found it.
        if nums[lo] <= nums[mid]:                  #: {nums[lo]} ≤ {nums[mid]}, so the left half is sorted. || {nums[lo]} > {nums[mid]}, so the cut is on the left, and the right half is sorted.
            if nums[lo] <= target < nums[mid]:     #: {target} lies between {nums[lo]} and {nums[mid]}. Go left. || {target} is not in the sorted left half. Go right.
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:     #: {target} lies between {nums[mid]} and {nums[hi]}. Go right. || {target} is not in the sorted right half. Go left.
                lo = mid + 1
            else:
                hi = mid - 1
    return -1                                      #: Not in the list.
@end

## Worked example 2: the smallest number
**Task.** Return the smallest number of a rotated list. Its position is also the place where the list was cut.

@ladder find_min_rotated

**Watch the best solution run:**

@trace find_min.py | Minimum of a rotated list
ptr nums: lo, mid, hi
win nums: lo .. hi
tab: lo; hi; mid; nums[mid]; nums[hi]=nums_[hi_]
run: find_min([4, 5, 6, 7, 0, 1, 2]) | Rotated
run: find_min([1, 2, 3, 4]) | Not rotated
---
def find_min(nums):
    lo, hi = 0, len(nums) - 1        #: The minimum is somewhere in the whole list.
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:     #:* {nums[mid]} > {nums[hi]}: the drop is after the middle. Drop index {mid} and all before it. || {nums[mid]} ≤ {nums[hi]}: from the middle to the end it only rises. The minimum is at index {mid} or before.
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]                  #: Only index {lo} is left: {nums[lo]}.
@end

@trick Compare with the right end
For the minimum, `nums[mid] > nums[hi]` gives a clear answer in every case. The left end does not: in `[1, 2, 3]` and in `[2, 3, 1]` the middle is larger than the left end, but the minimum is on different sides.
@end

## Worked example 3: a peak
**Task.** Find a number that is larger than its neighbours. The list is not sorted at all.

Stand in the middle and look right. If the next number is larger, you walk uphill. Outside the list counts as minus infinity, so the way must go down again at some point. There is a peak on that side.

@ladder find_peak

@dry find_peak

## Common mistakes
- **`nums[lo] < nums[mid]` without the `=`.** With two numbers left, `lo` and `mid` are the same place.
- **Comparing the target before you know the sorted half.** First find the sorted half, then check if the target lies in it.
- **Duplicates.** In `[1, 1, 1, 0, 1]` the comparison tells you nothing. Move one end by one step, and say that the worst case is now O(n).

## Practise
{{search_rotated}} {{find_min_rotated}} {{find_peak}}
