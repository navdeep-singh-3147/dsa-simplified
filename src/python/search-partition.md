title: Two sorted lists
lead: With several sorted lists, you do not search a position. You search a cut or a value. These are the hardest binary search questions, and they use the same first-yes idea.
---
## The idea
You and a friend each have a sorted pile of exam papers. You want the middle grade of both piles together. You do not have to merge them. You decide how many papers from your pile belong to the lower half. Your friend must then give the rest. If the two cuts fit together, you are done.

Two things can be searched here:

| You search | Works when | Check |
|---|---|---|
| **A cut** in one list | The other cut follows from it | Is everything on the left at most as large as everything on the right? |
| **A value** between smallest and largest | You can count quickly how many numbers are at most v | Are there at least k of them? |

## Worked example 1: median of two sorted lists
**Task.** Return the middle number of both lists together, in O(log(m + n)).

@pic cut

The two left parts together must hold half of all numbers. So if `a` gives `i` numbers, `b` gives `half - i`. There is only one unknown, `i`.

To check a cut, compare only the four numbers next to it:

- If the last blue number of `a` is larger than the first right number of `b`, `a` gave **too many**.
- If the last blue number of `b` is larger than the first right number of `a`, `a` gave **too few**.
- Otherwise the cut is correct.

@ladder median_two

@dry median_two

@trick Infinity for the missing neighbour
At the edge of a list there is no number next to the cut. Use minus infinity on the left and plus infinity on the right. Then the four comparisons work without special cases.
@end

@say How to present this problem
"The simple way joins both lists, O(m + n). I can already write that. For the logarithm I search how many numbers the shorter list gives to the left half. The other list gives the rest."
@end

## Worked example 2: the k closest numbers
**Task.** Return the `k` numbers closest to `x`, from a sorted list.

The answer has no gaps, so it is one window. You search its **start**.

@ladder closest_k

@dry closest_k

## Worked example 3: k-th smallest in a sorted grid
**Task.** Every row and every column is sorted. Return the k-th smallest number.

There is no single sorted list to search in. But for any value `v`, you can count the numbers up to `v` in O(n). Start at the top right: a number that is too large moves you left, a row that is counted moves you down.

@ladder kth_matrix

@dry kth_matrix

@trick Search the value, not the position
When you can count "how many are at most v" quickly, search `v`. This also solves "k-th smallest distance of a pair" and "k-th number in a multiplication table".
@end

## Go deeper
### k-th smallest of two lists
The median is only the case "k = half". For any `k`, compare the number at position `k // 2` in both lists. The smaller one, and everything before it, cannot be the k-th. Drop these numbers and continue with a smaller `k`.

```python run k-th smallest of two sorted lists
def kth(a, b, k):
    i = j = 0
    while True:
        if i == len(a):
            return b[j + k - 1]
        if j == len(b):
            return a[i + k - 1]
        if k == 1:
            return min(a[i], b[j])
        x = min(i + k // 2, len(a))           # look at the k/2-th number of each rest
        y = min(j + k // 2, len(b))
        if a[x - 1] <= b[y - 1]:
            k -= x - i                        # these from a are too small
            i = x
        else:
            k -= y - j
            j = y

print([kth([1, 3, 8], [2, 4, 6, 9], k) for k in range(1, 8)])
```

Each round halves `k`: O(log k).

## Common mistakes
- **Searching in the longer list.** Then `half - i` can be negative.
- **`(m + n) // 2` for the left half.** With an odd count, the extra number should be on the left. Use `(m + n + 1) // 2`.
- **Returning `mid` in a search by value.** `mid` may not exist in the grid. Return `lo` after the loop.
- **`abs()` in the k closest numbers.** It fails when the window is full of equal numbers.

## Practise
{{median_two}} {{closest_k}} {{kth_matrix}}
