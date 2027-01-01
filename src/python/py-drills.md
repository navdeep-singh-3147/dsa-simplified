title: Code drills for core Python
lead: Twelve short exercises. Most of them are real interview questions of the kind "what does this print?".
---
@html
<div id="drillUI" data-topic="Core Python"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `b = a` | One object or two? |
| `def f(x, out=[])` | Who shares this list? |
| A lambda in a loop | When is the variable looked up? |
| `[row] * n` | One row or n rows? |
| A list in the class body | One for all objects? |
| `x or default` | What about 0 and the empty text? |
