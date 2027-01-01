title: Which pattern do I use?
lead: Every heap problem asks the same thing: who is next? The patterns differ in what you keep.
---
## Ask these questions, from top to bottom
@choose
col: Do you need the k best? | Largest, closest, most frequent.
hp-topk | Heap with k items | The weakest one is on top
hp-beam | k best sequences | Beam search, top-k sampling
col: Are there many sorted sources? | Lists, files, pages of results.
hp-merge | Heap with the fronts | Take one, push the next of the same source
col: Do you need the middle? | Median of a stream.
hp-two | Two heaps | Small half and large half
col: Must you choose in an order? | Tasks, pauses, rooms.
hp-greedy | Most urgent first | Take the best, put it back later
@end

## Clue words
| Words in the question | First idea |
|---|---|
| "k largest", "k closest", "k most frequent" | [Heap with k items](#hp-topk) |
| "merge k sorted", "smallest range" | [Heap with the fronts](#hp-merge) |
| "median", "stream" | [Two heaps](#hp-two) |
| "least time", "cooldown", "no two next to each other" | [Most urgent first](#hp-greedy) |
| "how many rooms" | [End times in a heap](#intervals) |
| "cheapest way", "shortest path with weights" | [Dijkstra's algorithm](#gr-weight) |
| "beam", "best sequences" | [Beam search](#hp-beam) |
| "sort in place", "why is heapify O(n)" | [Build a heap](#hp-sort) |
| "can afford", "is free now", then "the best of them" | [Two structures](#hp-two) |

## Heap, sort or quickselect?
| Situation | Use | Cost |
|---|---|---|
| All data is there, you need everything in order | Sort | O(n log n) |
| All data is there, you need the k-th once | [Quickselect](#sorting) | O(n) on average |
| Data arrives one by one, or k is small | Heap with k items | O(n log k), space O(k) |
| You need the best again and again | Heap with all items | O(log n) each |

@trick Say the sort version first
"Sorting is O(n log n). Because k is much smaller than n, a heap with k items gives O(n log k) and only O(k) space." This one sentence covers both solutions.
@end

## Three tests for every solution
1. `k` is equal to n, or larger.
2. Equal priorities: does Python compare something that cannot be compared?
3. An empty heap: is there a check before `h[0]`?
