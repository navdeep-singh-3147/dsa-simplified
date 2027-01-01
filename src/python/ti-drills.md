title: Code drills for tries
lead: Twelve short exercises. Draw the letters as a tree for each one.
---
@html
<div id="drillUI" data-topic="Tries"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `node = root` | Is it inside the loop over the words? |
| `node[c] = {}` | Does it replace something that exists? |
| `return True` after the walk | Is the mark checked? |
| `node.items()` or `for k in node` | Is the mark skipped? |
