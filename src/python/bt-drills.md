title: Code drills for backtracking
lead: Twelve short exercises. Draw the tree of choices for two or three items.
---
@html
<div id="drillUI" data-topic="Backtracking"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `out.append(path)` | Is it a copy? |
| `path.append(x)` | Where is the `pop`? |
| `range(start, n)` or `range(n)` | Does the order matter? |
| `go(i)` or `go(i + 1)` | May an item be used again? |
| `i > 0` or `i > start` | Is the first one of this loop allowed? |
