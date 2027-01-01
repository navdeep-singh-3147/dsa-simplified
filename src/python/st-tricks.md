title: All stack and queue tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Match pairs](#st-match) | Push what opens. What closes must fit the top. Nothing may be left | O(n), O(n) |
| [Save the state](#st-eval) | At `[` save and start new, at `]` go back and join | O(n), O(n) |
| [Monotonic stack](#st-mono) | While the top is beaten: take it off and answer it | O(n), O(n) |
| [Stack with a minimum](#st-design) | Push pairs (value, smallest so far) | O(1) each |
| [Queue from two stacks](#st-design) | Turn over only when the second one is empty | O(1) on average |

## Every trick
@@TRICKS Stacks and queues@@

## Code to write without thinking
```python Lines that save time
pairs = {")": "(", "]": "[", "}": "{"}
if not stack or stack.pop() != pairs[c]: return False
b, a = stack.pop(), stack.pop()                     # right number first
while stack and a[stack[-1]] < x: j = stack.pop()   # next larger
q = deque(); q.append(x); q.popleft()               # queue
number = number * 10 + int(c)                       # read a number
```

## Before you say "done"
1. Is there a check for an empty stack before every `pop` and `[-1]`?
2. What happens with items that are left on the stack?
3. Did you explain why `while` inside `for` is still O(n)?
4. Equal values: `<` or `<=`?
