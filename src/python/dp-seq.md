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

**Nested envelopes** (width and height) are the same problem: sort by width, and for equal widths by height **downwards**. Then find the longest rising sequence of heights.

## Idea 2: states
Draw the situations in which you can be, and the arrows between them. Then keep the best value for each situation.

@graph The states of Buy and Sell with Cooldown. You can also stay free or keep holding
node free 50 90
node hold 210 90
node sold 130 200
edge free hold buy ->
edge hold sold sell ->
edge sold free wait ->
@end

@ladder stock_cooldown

@dry stock_cooldown

@trick All stock problems with one picture
A fee: subtract it at the sale. No cooldown: join sold and free. At most k sales: one pair of states for each sale. Change the picture first, then the lines follow.
@end

```python run At most two sales: four states
def two_sales(prices):
    buy1 = buy2 = float("-inf")
    sell1 = sell2 = 0
    for p in prices:
        buy1 = max(buy1, -p)
        sell1 = max(sell1, buy1 + p)
        buy2 = max(buy2, sell1 - p)
        sell2 = max(sell2, buy2 + p)
    return sell2

print(two_sales([3, 3, 5, 0, 0, 3, 1, 4]))
```

## Common mistakes
- **Returning `best[-1]`** for "ends here". The answer is `max(best)`.
- **Equal numbers.** `bisect_left` for strictly rising, `bisect_right` if equal numbers may follow.
- **Updating a state with a value of the same day.** Use one line with all states on the left, as above.
- **Starting `hold` at 0.** You do not own a share at the start: minus infinity.

## Practise
{{lis}} {{stock_cooldown}} {{max_subarray}}
