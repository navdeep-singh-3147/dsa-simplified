title: Which pattern do I use?
lead: Choosing the pattern is the hardest part of an array problem. Read the clues in the question, answer the questions from top to bottom, then train with the drill below.
---
## Ask these questions, from top to bottom
@pic pattern-chooser

One case is not in the chart, because there is no list to look at: if the question asks for the **smallest value that is enough**, [search the answer](#search-answer).

## Clue words
| Words in the question | First idea |
|---|---|
| "sorted array", "pair", "triplet" | [Two pointers](#two-pointers) |
| "have you seen", "duplicate", "count of" | [Hash map](#hash-lookup) |
| "longest / shortest subarray with ...", "at most k" | [Sliding window](#sliding-window) |
| "every k days", "moving average" | [Sliding window](#sliding-window) with a fixed size |
| "subarrays with sum equal to k", "range sum" | [Prefix sums](#prefix-sums) |
| "maximum sum", "best profit" | [Running best](#kadane) |
| "overlapping", "meetings", "free time" | [Intervals](#intervals) |
| "closest values", "order does not matter" | [Sort first](#sort-first) |
| "sorted" with "O(log n)" | [Binary search](#binary-search) |
| "smallest that is enough", "largest that is allowed" | [Search the answer](#search-answer) |
| "k-th largest", "top k" | [Quickselect or a heap](#sorting) |
| "in place", "O(1) space", "values from 1 to n" | [In-place tricks](#in-place) |
| "rotate", "spiral", "rows and columns" | [Matrix](#matrix) |
| "fewest jumps", "as many as possible", "smallest number of groups" | [Greedy](#gd-basics), if you can say why |
| "appears twice, except one", "without extra memory" | [XOR](#bi-xor) |
| "random", "equal chance", "stream" | [Random numbers in code](#bi-random) |

@trick "Values from 1 to n" is a strong clue
If every value fits an index, the array itself can be your table. You need no dict, and the space is O(1). See [First Missing Positive](#in-place).
@end

## Three pairs that people mix up
### Sliding window or prefix sums?
Both handle subarray sums. Look at the numbers and the question.

```text The same kind of question, two answers
sliding window:  positive numbers, "at least" or "longest"
nums = [2, 3, 1, 2, 4, 3]      shortest subarray with sum >= 7

prefix sums:     negative numbers, "exactly k" or "how many"
nums = [1, -1, 1, 1]           how many subarrays add up to 1?
```

A window works only if growing makes the sum larger and shrinking makes it smaller. One negative number breaks this rule.

### Hash map or two pointers?
| The list | You return | Use | Space |
|---|---|---|---|
| Not sorted | positions | hash map | O(n) |
| Sorted, or you may sort it | values | two pointers | O(1) |

Sorting first costs O(n log n) and loses the original positions. If you need positions, sort pairs of `(value, index)`.

### Running best or sliding window?
"Largest sum of any subarray" has no rule that a window could break or keep. You only decide at each step: continue, or start again. That is running best.

## Train your eye
Choose the pattern for each question. Do not solve it. Aim for less than 30 seconds each.

@html
<div class="w"><header>Drill · Spot the pattern<small>18 questions</small></header><div class="wb" id="pickUI"></div></div>
<script type="application/json" id="pickData">[
{"q":"The list is sorted. Find two numbers whose difference to the target sum is the smallest.","a":"Two pointers","w":"Sorted, and you look for a pair. Move the end that brings the sum closer."},
{"q":"Return the first number that has appeared before.","a":"Hash map","w":"\"Appeared before\" means a set of seen values."},
{"q":"Daily temperatures: find the highest average of any 7 days in a row.","a":"Sliding window","w":"A fixed size of 7 days. Add the day that enters, subtract the day that leaves."},
{"q":"How many subarrays have a sum of exactly 0? Numbers can be negative.","a":"Prefix sums","w":"Exact sum, a count, and negative numbers. Two equal running totals have a sum of 0 between them."},
{"q":"Meetings have a start and an end. Join those that overlap.","a":"Sort first","w":"After sorting by start, you only compare with the last joined meeting."},
{"q":"Daily gains and losses: which period gave the largest total gain?","a":"Running best","w":"The largest sum of a subarray. At each day: continue or start again."},
{"q":"Move all negative numbers to the end, keep the order of the others, and use no second list.","a":"In place","w":"One pointer reads, one marks the next free place."},
{"q":"The list is sorted. Find the first value that is at least 50, in O(log n).","a":"Binary search","w":"Sorted, and a border between too small and large enough."},
{"q":"Jobs must finish within 8 hours. What is the smallest number of GPUs that is enough?","a":"Binary search","w":"Search the answer. If 5 GPUs are enough, 6 are too, so there is one border."},
{"q":"You get 10,000 questions such as \"total sales from day i to day j\".","a":"Prefix sums","w":"Do the running totals once, then each answer is one subtraction."},
{"q":"Find the longest period in which at most 2 requests failed.","a":"Sliding window","w":"\"Longest\" with \"at most k\". Count the failures inside the window."},
{"q":"Return the positions of two prices that add up to a budget. The list is not sorted.","a":"Hash map","w":"Positions are needed, so do not sort. Look up budget minus price."},
{"q":"The list holds the numbers 1 to n with one missing. Find it with O(1) space.","a":"In place","w":"Values from 1 to n fit the indexes. The sum formula n(n+1)/2 also works."},
{"q":"Find the two values that are closest to each other.","a":"Sort first","w":"After sorting, the closest two are neighbours."},
{"q":"Shortest run of messages whose tokens add up to at least 4,000. All counts are positive.","a":"Sliding window","w":"\"Shortest\" with \"at least\", and positive numbers. Shrink while the sum is large enough."},
{"q":"Buy once and sell later for the highest profit.","a":"Running best","w":"Remember the lowest price so far. One pass."},
{"q":"Find all triples of values that add up to 0, without repeating a triple. You may sort.","a":"Two pointers","w":"3Sum: fix one number, then two pointers for the rest."},
{"q":"For every position, give the product of all other numbers. Division is not allowed.","a":"Prefix sums","w":"The same idea with products: everything on the left times everything on the right."}
]</script>
@end

When you miss one, ask which **word** in the question you overlooked. After 15 of 18, hide the pattern names in the [problem set](#problems) and choose for yourself.
