title: How backtracking works
lead: Try a choice, go on, and take it back. So you visit every possibility with only one path in memory.
---
## The idea
You are in a maze without a map. At each crossing you choose a way and go on. At a dead end you go back to the last crossing and try the next way. You do not draw a new maze each time. You only go back one step.

Backtracking is a depth-first walk through a **tree of choices**. This tree is never stored. It exists only in the calls.

@pic choices

## The template
```python Choose, go on, undo
def solve(input):
    out, path = [], []
    def go(state):
        if FINISHED(state):
            out.append(path[:])          # a copy!
            return
        for choice in CHOICES(state):
            if not ALLOWED(choice):      # cut this branch
                continue
            path.append(choice)          # 1. choose
            go(NEXT(state, choice))      # 2. go on
            path.pop()                   # 3. undo
    go(START)
    return out
```

Every problem in this topic fills the same four gaps: when is it finished, what are the choices, what is allowed, and what comes next.

## Worked example: all subsets
@ladder subsets

@dry subsets

@trick Store a copy
`out.append(path[:])`. The path is one single list that changes all the time. Without the copy, all your results are the same empty list at the end.
@end

@trick Append and pop are a pair
Write both lines first, then the call between them. What you change before the call, you must change back after it: the path, a set of used items, a mark in a grid.
@end

## List or text?
If the path is a **text** or a tuple, `go(i + 1, text + c)` makes a new one, and there is nothing to undo. It is shorter but copies at each step. With a **list** you must undo, but you copy only the results.

## How large can it be?
| Question | Number of results | n that is possible in a few seconds |
|---|---|---|
| Subsets | 2ⁿ | about 20 |
| Orders | n! | about 9 or 10 |
| k choices at each of n places | kⁿ | small |

@trick Read the limits
If the question says n ≤ 20 or n ≤ 10, it almost tells you to use backtracking. If n is 1,000, it must be something else, mostly [dynamic programming](#dp-basics).
@end

## Backtracking or dynamic programming?
- "**List** all ways" needs backtracking. The result itself is exponential.
- "**How many** ways", "the **best** way", "is it **possible**" can often be solved with dynamic programming, because many branches lead to the same rest.

## Common mistakes
- **No copy** of the path.
- **No undo**, or an undo only on some ways out of the loop.
- **Checking only at the end.** Cut a branch as soon as it cannot be right.
- **The same result in several orders.** Pass a start position.

## Practise
{{subsets}}
