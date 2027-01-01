title: Code drills for trees
lead: Twelve short exercises. Draw a tree with four or five nodes for each one.
---
@html
<div id="drillUI" data-topic="Trees"></div>
@end

`tree([1, 2, 3])` builds a tree, `levels(root)` turns it into a list, and `TreeNode` is already defined.

## What to look for
| In the code | Ask yourself |
|---|---|
| The first line | Is there a case for `None`? |
| `f(node.left)` alone on a line | Is the result used or lost? |
| `min` of both sides | What happens if one side is missing? |
| `node.left.val` | Can `node.left` be None? |
| A comparison with the children | Do nodes further up count too? |
