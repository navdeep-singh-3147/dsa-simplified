title: Code drills for advanced Python
lead: Twelve short exercises on generators, decorators, context managers and doing things at the same time.
---
@html
<div id="drillUI" data-topic="Advanced Python"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `yield` | When does the code before it run? |
| A generator in a variable | Is it used twice? |
| A wrapper | `wraps`? `*args, **kwargs`? `return`? |
| `yield` in a context manager | Is there a `finally`? |
| Threads | Waiting or computing? |
| `async def` | Is there a line that blocks? |
