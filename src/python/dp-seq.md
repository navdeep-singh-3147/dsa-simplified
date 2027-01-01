title: Sequences and states
lead: Two strong ideas. Ask for the best that ends exactly here. Or write down in which states you can be, and how you move between them.
---
## Idea 1: it ends here
"What is the longest rising sequence in this list?" is hard to extend. "What is the longest one that **ends with this number**?" is easy: look at the smaller numbers before it. At the end, take the largest of all answers. The [running best](#kadane) for arrays uses the same idea.

@ladder lis

@dry lis

@trick The sorted list of smallest ends
For each length, keep the smallest number with which such a sequence can end. A small end is easier to continue. This list stays sorted, so binary search finds the place.
@end

### How many, and which one?
Two normal follow-ups. Keep for each place the length, the number of ways, and where you came from.

```python run Count them, and show one
def lis_info(a):
    size, ways, before = [1] * len(a), [1] * len(a), [-1] * len(a)
    for i in range(len(a)):
        for j in range(i):
            if a[j] < a[i]:
                if size[j] + 1 > size[i]:
                    size[i], ways[i], before[i] = size[j] + 1, ways[j], j      # longer: start the count again
                elif size[j] + 1 == size[i]:
                    ways[i] += ways[j]                                         # the same length: more ways
    best = max(size)
    i, out = size.index(best), []
    while i >= 0:
        out.append(a[i])
        i = before[i]
    return best, sum(w for s, w in zip(size, ways) if s == best), out[::-1]

print(lis_info([1, 3, 5, 4, 7]))
```

**Nested envelopes** (width and height) are the same problem: sort by width, and for equal widths by height **downwards**. Then find the longest rising sequence of heights.

## Idea 2: states
Draw the situations in which you can be, and the arrows between them. Then keep the best value for each situation.

@graph The states of Buy and Sell with Cooldown. You can also stay free or keep holding
node free 50 30
node hold 210 30
node sold 130 140
edge free hold buy ->
edge hold sold sell ->
edge sold free wait ->
@end

@ladder stock_cooldown

@dry stock_cooldown

@trick All stock problems with one picture
A fee: subtract it at the sale. No cooldown: join sold and free. At most k sales: one pair of states for each sale. Change the picture first, then the lines follow.
@end

Fees, two sales and k sales are on the page [All stock problems](#dp-stock).

## Common mistakes
- **Returning `best[-1]`** for "ends here". The answer is `max(best)`.
- **Equal numbers.** `bisect_left` for strictly rising, `bisect_right` if equal numbers may follow.
- **Updating a state with a value of the same day.** Use one line with all states on the left, as above.
- **Starting `hold` at 0.** You do not own a share at the start: minus infinity.

## Practise
{{lis}} {{stock_cooldown}} {{max_subarray}}
