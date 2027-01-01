title: Code drills for design
lead: Twelve short exercises. For each class, say the rule that must always hold.
---
@html
<div id="drillUI" data-topic="Design a data structure"></div>
@end

`replay(Class, ("method", x), ...)` makes an object, calls the methods in order and returns all results.

## What to look for
| In the code | Ask yourself |
|---|---|
| Two structures in `__init__` | Does every method change both? |
| `min(...)`, `.remove(...)`, `list(...)` | Is there a hidden O(n)? |
| `get` | Does reading count as a use? |
| `len(...) > size` | Before or after adding? |
| A list in the class body | Do all objects share it? |
