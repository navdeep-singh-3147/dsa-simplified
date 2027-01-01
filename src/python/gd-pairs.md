title: Match two sides
lead: People and boats, children and cookies, workers and cities. Sort, then decide for the most difficult one first.
---
## The idea
You seat guests at a table. Begin with the guest who has the most special wish: for this guest, only one chair is possible. If you begin with the easy guests, the last one may have no chair left.

@steps
1. **Sort** both sides.
2. Look at the item with the **least freedom**: the heaviest, the smallest, the most expensive to change.
3. Give it the partner that **costs the others the least**.
4. Repeat.
@end

```python run Warm-up: children and cookies
def happy(children, cookies):
    children, i = sorted(children), 0
    for cookie in sorted(cookies):
        if i < len(children) and cookie >= children[i]:
            i += 1                       # the smallest cookie that is enough
    return i

print(happy([1, 2, 3], [1, 1]), happy([1, 2], [1, 2, 3]))
```

## Worked example 1: boats
@ladder boats

@dry boats

## Worked example 2: two cities
@ladder two_city

@dry two_city

@trick What does a change cost?
Start with one simple plan: everybody goes to A. Then each person has a price for changing to B. Now it is a question about **one** number for each person, and sorting solves it.
@end

## Worked example 3: a queue by height
@ladder queue_heights

@dry queue_heights

@trick An order in which nothing is destroyed later
Tall people first: a small one who is inserted later does not change their numbers. If your steps disturb each other, look for another order.
@end

## Common mistakes
- **Sorting by one side only,** such as the price for city A.
- **Comparing with the largest again and again** with `max()` and `remove()`. That is O(n²). Sort once and use pointers.
- **No rule for equal values.** Test with two equal items.

## Practise
{{boats}} {{two_city}} {{queue_heights}} {{two_sum_sorted}}
