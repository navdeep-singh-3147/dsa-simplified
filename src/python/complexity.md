title: Big O in simple words
lead: Big O says how the work grows when the input grows. You need it for two things: to choose an approach before you code, and to defend it afterwards.
---
## The idea
Do not count seconds. Ask: **if the list gets ten times longer, how much more work is it?**

| Big O | Ten times more input means | Typical code |
|---|---|---|
| **O(1)** | the same work | read `a[i]`, look up a dict |
| **O(log n)** | about 3 steps more | binary search |
| **O(n)** | 10 times more | one loop |
| **O(n log n)** | a little over 10 times more | sorting |
| **O(n²)** | 100 times more | a loop inside a loop |
| **O(n³)** | 1,000 times more | three loops |

Move the slider and watch O(n²) become impossible:

@html
<div class="w"><header>Simulator · How long would it take?<small>one step per item, plain Python</small></header><div class="wb" id="growUI"></div></div>
@end

## Read the size, guess the solution
The question usually gives a maximum length. It tells you which Big O they expect. Python does very roughly 10 to 50 million simple steps per second, so:

| Longest input | You can afford | Think of |
|---|---|---|
| up to 20 | O(2ⁿ) | try all combinations |
| up to 500 | O(n³) | three loops |
| up to 5,000 | O(n²) | two loops |
| up to 1,000,000 | O(n) or O(n log n) | hash map, two pointers, window, sorting |
| 10⁹ and more | O(log n) or O(1) | binary search, a formula |

@trick The input size gives the answer away
If n is up to 100,000, an O(n²) solution needs 10 billion steps. So the expected answer is O(n) or O(n log n). That leaves the hash map, two pointers, the sliding window, prefix sums or sorting.
@end

## How to count
@steps
1. **Steps after each other: add, then keep the larger.** A sort and one loop is O(n log n) + O(n) = O(n log n).
2. **Steps inside each other: multiply.** A loop of n with a loop of n inside is O(n²).
3. **Drop fixed numbers.** Three loops one after the other are O(3n), which is O(n).
4. **Different inputs get different letters.** Two lists with n and m items give O(n + m) or O(n × m), and not O(n²).
@end

## Hidden loops in Python
One line can hide a whole loop. This is the most common mistake in Python interviews:

```python Looks like one loop, is O(n²)
for x in nums:
    if x in other_list:        # searches the whole list each time
        ...
    total = sum(nums[:i])      # copies and adds each time
    result = result + [x]      # copies the whole result each time
    nums.pop(0)                # moves every item each time
```

```python The same work in O(n)
other = set(other_list)        # once, before the loop
for x in nums:
    if x in other:             # O(1)
        ...
    total += x                 # keep a running total
    result.append(x)           # O(1)
```

## A loop in a loop can still be O(n)
In a [sliding window](#sliding-window) there is a `while` inside a `for`. Many people say O(n²), and that is wrong.

Count how often the inner line runs **in total**, not per round. The pointer `left` only moves forward, and it can move at most n times in the whole run. So the work is at most n for `right` plus n for `left`, which is O(2n) = O(n).

```python run Count the real steps
def steps(nums, target):
    left = total = outer = inner = 0
    for x in nums:
        outer += 1
        total += x
        while total >= target:
            inner += 1
            total -= nums[left]
            left += 1
    return outer, inner

for n in (1000, 10000):
    print(n, "numbers: outer", *steps([1] * n, 5), "inner")
```

## Space: count what you add
Space means **extra** memory. The input does not count, and usually the output does not either, but say so.

| You use | Extra space |
|---|---|
| A few variables | O(1) |
| A dict or set of what you saw | O(n) |
| A slice such as `nums[1:]` | O(n), because it is a copy |
| `sorted(nums)` | O(n), a new list |
| `nums.sort()` | up to O(n) in Python, although it changes the list itself |
| Recursion | O(depth), because each open call is kept |

@say How to say it in one breath
"Time is O(n), because each pointer moves forward at most n times. Space is O(1), because I keep only three numbers."
@end

Always give the reason after "because". "O(n)" alone sounds learned by heart.

## Go deeper: where log n comes from
log₂ n answers the question: **how often can you halve n until 1 is left?**

| n | log₂ n |
|---|---|
| 8 | 3 |
| 1,000 | about 10 |
| 1,000,000 | about 20 |
| 1,000,000,000 | about 30 |

You see it whenever the work is cut in half each round: binary search, the levels of merge sort, one step in a heap, the height of a balanced tree.

## Go deeper: the cost of recursion
Draw the levels. Count the work on each level, then add the levels.

```text Merge sort: every level costs n
level 0:   n                          = n
level 1:   n/2 + n/2                  = n
level 2:   n/4 + n/4 + n/4 + n/4      = n
...        log n levels               total n log n

Quickselect: every level costs half of the one before
n + n/2 + n/4 + n/8 + ...             is less than 2n, so O(n)

Two calls with n - 1: every level costs double
1 + 2 + 4 + 8 + ... + 2ⁿ              is about 2 × 2ⁿ, so O(2ⁿ)
```

| The function does | Time |
|---|---|
| One call with n/2, O(1) work | O(log n) |
| One call with n/2, O(n) work | O(n) |
| Two calls with n/2, O(1) work | O(n) |
| Two calls with n/2, O(n) work | O(n log n) |
| One call with n − 1, O(1) work | O(n) |
| One call with n − 1, O(n) work | O(n²) |
| Two calls with n − 1 | O(2ⁿ) |

## Go deeper: best, average and worst case
Big O without another word means the **worst case**. Say so when the average is different:

- **Quicksort:** O(n log n) on average, O(n²) in the worst case.
- **Dict lookup:** O(1) on average, O(n) in the worst case.
- **`append`:** O(1) amortised. One append can be O(n), but n appends together are O(n). This is a promise about the total, not about luck.

@trick Two letters for two sizes
With two lists, say O(n + m) or O(n × m). With a grid, O(R × C). With words, name the length too: sorting n words of length L costs O(n log n × L), because each comparison reads up to L letters.
@end

## A dict is O(1) on average
In theory many keys can land in the same place, and then a lookup gets slow. In practice this almost never happens with numbers and text. "O(1) on average" is the exact answer.

## Check yourself
Open the [code drills](#drills) and do the kinds "Predict" and "Count the cost". They use the ideas from this page.
