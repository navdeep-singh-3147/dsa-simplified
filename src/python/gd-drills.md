title: Code drills for greedy
lead: Twelve short exercises. Ask each time: why is this choice safe?
---
@html
<div id="drillUI" data-topic="Greedy"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `sorted(..., key=...)` | Is it the right key? Can you give a counterexample? |
| `if i == end` | Is `far` updated before it? |
| A loop to the last place | Must the last place be included? |
| `max()` inside a loop | Would sorting once be enough? |
| No sort and no reason | Is it really greedy, or is it dynamic programming? |
