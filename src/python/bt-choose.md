title: Choose some items
lead: The order does not matter. So move only forward through the list, and every combination appears exactly once.
---
## The idea
You pack a bag for a trip. "Book, then hat" and "hat, then book" is the same bag. To avoid packing it twice, you go along the shelf from left to right and never turn back.

## The template
```python Only forward
def go(start, left):
    if left == 0:
        out.append(path[:])
        return
    for i in range(start, len(nums)):
        if nums[i] > left:
            break                     # the list is sorted, so all others are too large
        path.append(nums[i])
        go(i, left - nums[i])         # i: again allowed.   i + 1: each one once
        path.pop()
```

## Worked example 1: combinations with a sum
@ladder combination_sum

@dry combination_sum

@trick Sort, then break
In a sorted list, the first number that is too large ends the loop. `continue` would test all the others for nothing.
@end

## Worked example 2: equal numbers
@ladder subsets_dup

@dry subsets_dup

@trick Skip equal ones in the same loop
`if i > start and nums[i] == nums[i - 1]: continue`. One loop fills **one place** of the path. At one place, each value should be tried once.
@end

## Worked example 3: one choice from each list
Here every level has its **own** list of choices.

@ladder letter_combinations

@dry letter_combinations

## Worked example 4: settings for an experiment
The same pattern with a limit that cuts early.

@ladder grid_configs

@dry grid_configs

@say Know the library too
"`itertools` has `combinations`, `permutations` and `product`. I use them at work. I write the recursion here, because I want to stop early when a part is already wrong." This is a good answer when somebody asks why you do not use them.
@end

## Worked example 5: equal numbers and a sum
@ladder combination_sum2

@dry combination_sum2

## Worked example 6: put things into groups
@ladder equal_groups

@dry equal_groups

@trick Three cuts that always help
**Sort** so that the critical ones come first, **stop** when a limit is reached, and **skip** choices that look the same as one you already tried.
@end

## Go deeper: combinations of k numbers
If not enough numbers are left to reach k, stop.

```python run Exactly k numbers, with an early stop
def choose(n, k):
    out, path = [], []
    def go(start):
        if len(path) == k:
            out.append(path[:])
            return
        for x in range(start, n - (k - len(path)) + 2):     # enough must be left
            path.append(x)
            go(x + 1)
            path.pop()
    go(1)
    return out

print(choose(4, 2))
```

## Common mistakes
- **`go(start + 1)`** in place of `go(i + 1)`. Then items from before come again.
- **Skipping with `i > 0`** in place of `i > start`. Then `[2, 2]` is never found.
- **Not sorting** before the skip.

## Practise
{{combination_sum}} {{subsets_dup}} {{letter_combinations}} {{grid_configs}} {{combination_sum2}} {{equal_groups}}
