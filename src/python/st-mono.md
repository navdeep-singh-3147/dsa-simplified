title: Monotonic stack
lead: A stack whose values only rise or only fall. It finds the next larger or smaller item for all positions in one walk.
---
## The idea
People stand in a line and look to the right. Each one asks: who is the next person taller than me? Short people behind a tall one are no longer important for anybody on the left. So you can forget them.

"Monotonic" means: the values go only in one direction. On the stack are the items that still **wait** for their answer. When a larger value comes, it answers all smaller ones on top. Then it waits itself.

## The template
```python The next larger value
stack = []                                  # positions that wait
for i, x in enumerate(a):
    while stack and a[stack[-1]] < x:       # x is the answer for the top
        j = stack.pop()
        answer[j] = x                       # or i - j, or an area
    stack.append(i)
```

| You want the next ... | Take off while the top is ... | The stack then |
|---|---|---|
| larger | `< x` | falls |
| larger or equal | `<= x` | falls strictly |
| smaller | `> x` | rises |
| smaller or equal | `>= x` | rises strictly |

@trick Why it is O(n) with a while inside a for
Each item goes onto the stack once and comes off at most once. So all rounds of the `while` together are at most n. Interviewers ask this almost every time.
@end

## Worked example 1: wait for a warmer day
@ladder daily_temperatures

@dry daily_temperatures

## Worked example 2: the smallest number
@ladder remove_digits

@dry remove_digits

## Worked example 3: the largest rectangle
This one is famous and hard. The stack tells you **both** ends of each bar: the new bar is the first lower one on the right, and the item below on the stack is the first lower one on the left.

@ladder largest_rectangle

@dry largest_rectangle

@trick A last item that clears the stack
Add a 0 at the end (or a very large value for "next larger"). It takes everything off the stack. So the loop handles the rest, and you need no second loop.
@end

## Go deeper: in a circle
**Task.** The list is a circle: after the last item comes the first one. Find the next larger value for each item. Walk through the list **twice** with `i % n`, and push only in the first round.

```python run Next larger in a circle
def next_larger(a):
    n = len(a)
    out, stack = [-1] * n, []
    for i in range(2 * n):
        while stack and a[stack[-1]] < a[i % n]:
            out[stack.pop()] = a[i % n]
        if i < n:
            stack.append(i)
    return out

print(next_larger([1, 2, 1]), next_larger([5, 4, 3]))
```

The [maximum of every window](#sliding-window) uses the same idea with a deque, because items also leave at the other end.

## Common mistakes
- **Storing values.** Store positions. You need them for distances and widths.
- **`<` or `<=`.** Test with two equal values.
- **Forgetting the rest** on the stack at the end. These items have no answer.

## Practise
{{daily_temperatures}} {{remove_digits}} {{largest_rectangle}}
