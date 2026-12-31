title: Code drills for binary search
lead: Sixteen short exercises. Most mistakes in binary search are one character long, so train your eye for them.
---
@html
<div id="drillUI" data-topic="Binary search"></div>
@end

## What to look for
| In the code | Ask yourself |
|---|---|
| The loop line | `<=` or `<`? Does it fit the updates? |
| `lo = mid` | Is `mid` rounded up? If not, two candidates never end. |
| `hi = len(nums)` | Can the code read `nums[hi]`? |
| The return line | Can the result be "none"? |

Do these after [the two templates](#binary-search), and again the evening before an interview.
