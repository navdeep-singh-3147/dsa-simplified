title: Code drills for stacks and queues
lead: Twelve short exercises. Draw the stack on paper after each step.
---
@html
<div id="drillUI" data-topic="Stacks and queues"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `stack[-1]` or `stack.pop()` | Can the stack be empty here? |
| `return True` at the end | May something still be open? |
| `a.pop(0)` | Should it be a `deque`? |
| `a, b = s.pop(), s.pop()` | Which one is the right number? |
| `while` inside `for` | Does each item go on and off only once? |
