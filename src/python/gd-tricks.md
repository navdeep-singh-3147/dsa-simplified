title: All greedy tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Is greedy right?](#gd-basics) | Search a counterexample, then say the swap argument | |
| [Find the sort key](#gd-basics) | Compare two neighbours: when is a swap better? | |
| [Reach](#gd-reach) | `far = max(far, i + nums[i])`, a jump at the end of each ring | O(n) |
| [Circle with fuel](#gd-reach) | Tank below 0: start behind this place | O(n) |
| [Pairs](#gd-pairs) | The heaviest with the lightest | O(n log n) |
| [Two choices each](#gd-pairs) | Sort by the price of a change | O(n log n) |
| [Cut](#gd-split) | The end is the last place of every letter in the part | O(n) |
| [Two neighbours](#gd-split) | One pass for each side, then the maximum | O(n) |
| [Most intervals](#intervals) | Sort by the **end** | O(n log n) |
| [Two smallest again and again](#gd-basics) | A heap, as for Huffman codes | O(n log n) |

## Every trick
@@TRICKS Greedy@@

## Before you say "done"
1. Did you look for a counterexample with three small numbers?
2. Can you say in one sentence why the first choice is safe?
3. What happens with equal values?
4. If you are not sure: say it, and offer dynamic programming.
