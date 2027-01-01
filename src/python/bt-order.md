title: Try every order
lead: Every item that is not used yet can come next. A set remembers what is in use.
---
## The idea
Three friends sit on a bench. Anybody can take the first seat. For the second seat, two are left. For the last one there is only one. So there are 3 · 2 · 1 = 6 ways.

@ladder permutations

@dry permutations

@trick Two changes from subsets
The loop starts at 0 and not at `start`, and a `used` set prevents taking an item twice. The rest of the template is the same.
@end

## Go deeper
### Equal items
**Task.** `[1, 1, 2]` has only 3 different orders. Count the items. At each place, try each **value** once, if some of it is left.

```python run Orders with equal items
from collections import Counter

def orders(nums):
    left, out, path = Counter(nums), [], []
    def go():
        if len(path) == len(nums):
            out.append(path[:])
            return
        for x in left:
            if left[x]:
                left[x] -= 1
                path.append(x)
                go()
                path.pop()
                left[x] += 1
    go()
    return out

print(orders([1, 1, 2]))
```

@trick A Counter in place of sort and skip
With a count for each value, doubles cannot appear. It is easier to explain than the rule with `used[i - 1]`.
@end

### Only the next order
If you need only the order that comes after the current one, do not build all of them. [Next Permutation](#in-place) does it in O(n).

### The best order
"In which order should I visit n cities?" has n! answers. For n up to about 20, dynamic programming over sets does it in O(n² · 2ⁿ). For large n, one uses good guesses in place of the exact best.

## Common mistakes
- **`if x in path`.** It works, but it is O(n) for each check. Use a set.
- **Forgetting to remove** from `used`.
- **A set of values** when values can repeat. Then use positions or a Counter.

## Practise
{{permutations}} {{next_permutation}}
