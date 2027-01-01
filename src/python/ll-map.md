title: Which pattern do I use?
lead: There are only four tools for linked lists. Hard problems combine two or three of them.
---
## Ask these questions, from top to bottom
@choose
col: Must the order change? | Turn around, swap, or go backwards.
ll-reverse | Reverse | Turn each arrow, with prev and cur
ll-reverse | Reverse a part | Connect both ends again
col: Do you need a special place? | The middle, a circle, or n from the end.
ll-fast | Slow and fast | The middle, or a circle
ll-fast | Two with a gap | The n-th node from the end
col: Do you build or join lists? | The result grows node by node.
ll-merge | Dummy and tail | Merge, add, split into groups
@end

## Clue words
| Words in the question | First idea |
|---|---|
| "reverse", "in pairs", "in groups" | [Reverse](#ll-reverse) |
| "middle", "second half" | [Slow and fast](#ll-fast) |
| "cycle", "circle", "loop" | [Slow and fast](#ll-fast) |
| "n-th from the end", "in one pass" | [Two pointers with a gap](#ll-fast) |
| "merge", "sorted lists", "add" | [Dummy node and tail](#ll-merge) |
| "palindrome", "reorder", "first, last, second ..." | Middle, then reverse, then walk together |
| "O(1) access" and "remove" | A dict with a [doubly linked list](#de-cache) |
| "from place a to b", "copy", "random pointer", "remove all repeated", "rotate" | [Rewire and copy](#ll-rewire) |

## Hard problems are combinations
```text Three problems, the same parts
palindrome list     find the middle + reverse the half + compare
reorder list        find the middle + reverse the half + merge in turn
sort a list         find the middle + sort both halves + merge
```

@trick Say the parts first
"I find the middle, reverse the second half, then merge." One sentence like this shows that you have a plan. Then write each part as its own small function if you have time.
@end

## The easy way first
For every linked list problem there is a first version: copy the values into a Python list, solve it there, and build a new list. It is O(n) time and O(n) space. Say it in one sentence. The interviewer will then ask for O(1) space, and that is where these patterns begin.

## Three tests for every solution
1. An empty list: does `None` work?
2. One node: does `node.next` exist?
3. Two nodes, or an even and an odd count: is the middle where you think it is?
