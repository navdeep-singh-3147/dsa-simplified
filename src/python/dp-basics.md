title: How dynamic programming works
lead: Solve each small question once, write the answer down, and build the large answer from it. That is all. The name is the most difficult part.
---
## The idea
What is 1 + 1 + 1 + 1 + 1? You say 5. And if I add one more? You say 6 at once, without counting again. You remembered the 5.

Dynamic programming (DP) is recursion with a memory. It helps when two things are true:

1. The answer is built from answers to **smaller questions** of the same kind.
2. The same small questions come **again and again**.

## One problem in four stages
Every DP problem can go through these stages. In an interview, go through them in this order and say what each one improves.

@ladder climb_stairs

@dry climb_stairs

```python run Stage 2 in one line: @cache
from functools import cache

@cache                          # remembers the result for every n
def climb(n):
    return 1 if n <= 1 else climb(n - 1) + climb(n - 2)

print(climb(90))
```

@trick Start with @cache
Write the plain recursion, and put `@cache` above it. This is already a correct solution with the best time. Then offer to turn it into a table. Most interviewers accept this order.
@end

## Five steps for every problem
@steps
1. **Question.** Say in one sentence what `f(i)` means. "f(i) is the number of ways to reach stair i."
2. **Last step.** What was the last decision? "The last move was 1 or 2 steps."
3. **Formula.** "f(i) = f(i − 1) + f(i − 2)."
4. **Start.** The smallest cases: "f(0) = 1, f(1) = 1."
5. **Order and answer.** Small to large. The answer is f(n).
@end

@trick Ask about the last step
Not "what do I do first?" but "what was the last thing that happened?". The last coin, the last house, the last letters. This one question gives you the formula in most problems.
@end

## What does it cost?
**Number of different questions × work for one question.** The stairs have n questions with O(1) work: O(n). A table with m rows and n columns and O(1) work is O(m · n).

## Memoization or a table?
| | Recursion with `@cache` | Table |
|---|---|---|
| Writing it | Easy, close to the formula | You must find the order yourself |
| Computes | Only the questions that are needed | All of them |
| Problem in Python | Stops at about 1,000 open calls | None |
| Saving space | Not possible | Often: keep only the last row |

## When is it not DP?
- **List all solutions:** [backtracking](#bt-basics).
- **Always taking the best now is proven to work:** greedy, as in [interval problems](#intervals).
- **The small questions never repeat:** plain recursion, as in merge sort.

## Common mistakes
- **No clear sentence** for what `f(i)` means. Then every index is a guess.
- **Wrong start values.** Number of ways for 0 is mostly 1, not 0.
- **`[[0] * C] * R`.** All rows are the same list. Write `[[0] * C for _ in range(R)]`.
- **Lists as arguments of a cached function.** Use positions, or tuples.

## Practise
{{climb_stairs}}
