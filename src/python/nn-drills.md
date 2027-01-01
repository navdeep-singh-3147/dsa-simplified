title: Code drills for neural networks
lead: Twelve short exercises. Write the shape of each array and of each gradient.
---
@html
<div id="drillUI" data-topic="Neural networks"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `sum()` without an axis | Does it add over the batch? |
| `g += ...` | Is the gradient made new in each step? |
| A random mask | Is it off in production? |
| `w2 -= ...` before `w1` | Are all gradients already computed? |
| `zeros` for the weights | Are all neurons equal? |
