title: Code drills for dynamic programming
lead: Twelve short exercises. Fill a small table on paper for each one.
---
@html
<div id="drillUI" data-topic="Dynamic programming"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| `best[0]` | What is the answer for nothing? |
| `range(x, n)` or `range(n, x, -1)` | May an item be used again? |
| Two loops | Items outside or sums outside? |
| `a[i]` next to `t[i]` | Is there a shift by one? |
| `[[0] * C] * R` | Are all rows the same list? |
