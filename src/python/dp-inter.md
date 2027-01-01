title: Intervals
lead: The answer for a part from i to j comes from smaller parts inside it. So solve the short parts first.
---
## The idea
To fold a long strip of paper, you first know how to fold all shorter ones. The state has two numbers: the **start** and the **end** of the part. There are n² / 2 parts.

```text Which cells does t[i][j] need? (rows: start i, columns: end j)
        j=0   1    2    3
i=0      a    b    c    ?        ? needs the cells to its left
i=1           d    e    f        and below it
i=2                g    h
i=3                     k
```

So fill from the **bottom row to the top**, and each row from left to right. Or fill by the length of the part.

@trick i backwards, j forwards
`for i in range(n - 1, -1, -1): for j in range(i + 1, n):`. Then `t[i + 1][...]` and `t[i][j - 1]` are always ready. Write this frame first.
@end

## Worked example 1: look at both ends
@ladder palindrome_subseq

@dry palindrome_subseq

## Worked example 2: which one is the last?
@ladder burst_balloons

@dry burst_balloons

@trick Choose the last one
If the first choice mixes both sides, ask for the **last** one. At that moment everything else is gone, its neighbours are fixed, and both sides are independent.
@end

### The same frame: cut a stick
A cut costs the length of the piece that you cut. In which order do you cut? For each piece, try every cut as the first one.

```python run Cheapest order of the cuts
def cut_cost(length, cuts):
    a = [0] + sorted(cuts) + [length]
    n = len(a)
    t = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(i + 2, n):
            t[i][j] = a[j] - a[i] + min(t[i][k] + t[k][j] for k in range(i + 1, j))
    return t[0][-1]

print(cut_cost(7, [1, 3, 4, 5]))
```

**Multiplying a chain of matrices** is this too. (10 × 30) · (30 × 5) · (5 × 60) costs 4,500 or 27,000 multiplications, depending on the brackets. `np.einsum` with `optimize=True` and `torch` solve this problem for you.

## Worked example 3: only the end matters
Sometimes one number is enough, because the part always begins at 0. Then it is [one line](#dp-line) with a list of palindromes.

@ladder palindrome_cuts

@dry palindrome_cuts

@say How you find the recurrence
"The state is a part from i to j. What is the last decision for this part? I try every possible one, and each splits it into parts that are already solved. That is n² states with n choices: O(n³)."
@end

## Common mistakes
- **i forwards.** Then the cells below are still 0, and the result is wrong without an error.
- **Parts with one or no element.** They are the start values. Write them down first.
- **Borders in or out?** In "Burst Balloons", i and j do not belong to the part. Say it in a comment.

## Practise
{{palindrome_subseq}} {{burst_balloons}} {{palindrome_cuts}} {{longest_palindrome}}
