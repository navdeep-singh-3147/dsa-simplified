title: Code drills for NumPy
lead: Twelve short exercises. Write the shape of every array next to it.
---
@html
<div id="drillUI" data-topic="NumPy"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `x / x.sum(axis=1)` | Is `keepdims=True` missing? |
| `reshape` | Does it split an axis, or should it be `transpose`? |
| `a[idx] += ...` | Can an index appear twice? |
| `y = x[:]` | Is it a view? Will it be changed? |
| `a[:, None] - b` | How large is the array in the middle? |
