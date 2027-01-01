title: Code drills for AI tools
lead: Twelve short exercises with the bugs that really happen in AI products.
---
@html
<div id="drillUI" data-topic="AI tools"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `except Exception` | Does a real error disappear? |
| `def f(x, history=[])` | Who shares this list? |
| A cache key | Does it contain everything that changes the answer? |
| Cutting a list of messages | Is the system message still there? |
| A loop with a model | What stops it? |
