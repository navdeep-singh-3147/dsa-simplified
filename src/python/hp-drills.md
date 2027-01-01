title: Code drills for heaps
lead: Twelve short exercises. Draw the heap as a tree when you are not sure.
---
@html
<div id="drillUI" data-topic="Heaps"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `heappush(h, -x)` | Is the minus turned back when it is read? |
| `h[1]`, `h[-1]` | Only `h[0]` is known |
| `(priority, object)` | What happens with equal priorities? |
| `len(h) > k` | Who leaves, the best or the weakest? |
| `x in h` | This is O(n) |
