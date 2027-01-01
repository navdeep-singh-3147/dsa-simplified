title: Code drills for transformers
lead: Twelve short exercises. Write B, T, D and V next to every array.
---
@html
<div id="drillUI" data-topic="Transformers and LLMs"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `softmax` | Along which axis? |
| A mask | Before the softmax? Who can see whom? |
| `reshape` with heads | Is there a `transpose` next to it? |
| `range(n)` for positions | Does it go on with a cache? |
| `tokens` as target | Is it shifted by one? |
