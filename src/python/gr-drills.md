title: Code drills for graphs
lead: Twelve short exercises. Draw the nodes and arrows for each one.
---
@html
<div id="drillUI" data-topic="Graphs"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `todo.append(y)` | Is `y` marked as seen at the same moment? |
| `seen = []` | Should it be a set? |
| `near[a].append(b)` | Is the other direction needed too? |
| `parent[a] = b` | Are `a` and `b` leaders? |
| `grid[a][b]` | Can `a` or `b` be negative? |
