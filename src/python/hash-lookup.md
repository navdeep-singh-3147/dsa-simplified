title: Hash map lookup
lead: Remember what you have already seen, so that you never search for it again. This turns many O(n²) solutions into O(n).
---
## The idea
You sort returned parcels. For each one you ask: "Has this order number come in before?" Without notes, you search through all earlier parcels each time. With a list of numbers on the wall, one look is enough.

A dict or a set is that list on the wall. A lookup costs O(1) on average, however long the list is.

- **Set:** you only need to know *whether* you have seen it.
- **Dict:** you also need to know *where* or *how often*.

## When to use it
- The question asks for a pair, a duplicate, a count or a group.
- The list is **not sorted**, or you must return the original positions.
- Your slow solution contains `if y in list` inside a loop.

## The template
```python Look up first, store second
seen = {}
for i, x in enumerate(nums):
    want = ...              # what would complete x?
    if want in seen:        # 1. ask about the past
        ...                 #    found: use seen[want]
    seen[x] = i             # 2. then add x to the past
```

**The rule of the loop:** at the start of round `i`, `seen` holds everything before index `i`, and nothing else.

@trick Look up before you store
If you store first, an element can match itself. In `[3, 2, 4]` with target 6, the 3 would find itself, and you return `[0, 0]`.
@end

## Worked example 1: Two Sum
**Task.** Return the positions of the two numbers that add up to `target`.

Walk through the three solutions as you would in the interview. Each one ends with the question that leads to the next.

@ladder two_sum

**Watch the best solution run:**

@trace two_sum.py | Two Sum
ptr nums: i
hide: nums_, target
tab: i; x; need; seen before=seen_
run: two_sum([2, 7, 11, 15], 9) | Normal case
run: two_sum([3, 2, 4], 6) | A number must not match itself
run: two_sum([3, 3], 6) | Two equal numbers
run: two_sum([1, 2], 10) | No answer
---
def two_sum(nums, target):
    seen = {}                   #: `seen` will hold number → index. It is empty at the start.
    for i, x in enumerate(nums):
        need = target - x       #: At index {i} the number is {x}. Its partner must be {target} − {x} = {need}.
        if need in seen:        #:* Is {need} in `seen`? Yes, at index {seen[need]}. We have the pair. || Is {need} in `seen`? No.
            return [seen[need], i]  #: Return both positions.
        seen[x] = i             #: Store {x} → {i}, for the numbers that come later.
    return []                   #: The loop has ended without a pair.
@end

**Say it:** "I keep a dict from number to index. For each number I look up its partner before I store it."

## Worked example 2: Longest Consecutive Sequence
**Task.** Return the length of the longest run such as 1, 2, 3, 4, where the numbers are in any order. Aim for O(n).

@ladder longest_consecutive

**Watch the best solution run:**

@trace longest_consecutive.py | Longest Consecutive Sequence
hide: nums
tab: x; is x a start?='yes' if x - 1 not in s else 'no'; best before=best
run: longest_consecutive([100, 4, 200, 1, 3, 2]) | Normal case
run: longest_consecutive([5, 5, 6]) | Duplicates
run: longest_consecutive([]) | Empty list
---
def longest_consecutive(nums):
    s = set(nums)               #: The set removes duplicates and answers "is it there?" in O(1).
    best = 0                    #: Start with 0, which is also right for an empty list.
    for x in s:
        if x - 1 not in s:      #:* {x - 1} is missing, so {x} starts a run. Count from here. || {x - 1} is in the set, so {x} is inside a run. Skip it.
            y = x
            while y + 1 in s:   #: {y + 1} is there too, so go on. || {y + 1} is missing. The run ends at {y}.
                y += 1
            best = max(best, y - x + 1)  #: This run goes from {x} to {y}, so its length is {y - x + 1}. The best is {best}.
    return best                 #: All numbers are checked.
@end

A set has no fixed order, so your computer may visit the numbers in another order. The answer is the same.

## Variations
| Question | What to store |
|---|---|
| Is there a duplicate? | set of values |
| Is there a duplicate within k positions? | value → last index |
| How often does each value occur? | `Counter`: value → count |
| Which subarray adds up to k? | running total → count, see [prefix sums](#prefix-sums) |
| Which words are anagrams? | sorted letters → list of words |

```python run A duplicate within k positions
def near_duplicate(nums, k):
    last = {}
    for i, x in enumerate(nums):
        if x in last and i - last[x] <= k:
            return True
        last[x] = i           # overwrite: only the nearest one matters
    return False

print(near_duplicate([1, 2, 3, 1], 3), near_duplicate([1, 2, 3, 1], 2))
```

@trick Only things that cannot change can be keys
A list as a key raises `TypeError: unhashable type: 'list'`. Use a tuple: `seen[tuple(row)] = i`. For a group without order, use `tuple(sorted(items))` or a `frozenset`.
@end

## Common mistakes
- **`if seen.get(need):` instead of `if need in seen:`** Index 0 counts as false, so you miss a pair that starts at position 0.
- **A list instead of a set.** `if x in seen_list` is O(n), and you are back at O(n²).
- **Saying "O(1) space".** The dict can grow to n entries. The space is O(n).

## The follow-up they like
@q What if the data does not fit in memory?
Split it by hash into files, so that equal values land in the same file. Then handle one file at a time. For numbers in a small range, use an array of counts. For "have I probably seen this?", a Bloom filter needs little memory but can wrongly say yes.
@end
@q What if the list is sorted?
Then use [two pointers](#two-pointers): still O(n), but with O(1) space.
@end

## Go deeper
### How a hash map works inside
@steps
1. Python calculates a number from the key, the **hash**: `hash("pen")`. The same key always gives the same number while the program runs.
2. The remainder of this number gives a place in an internal table.
3. If another key already sits there, that is a **collision**. Python then tries further places by a fixed rule.
4. It compares the key at that place with yours, because two keys can share a place.
5. When about two thirds of the table are full, Python builds a larger table and places all keys again.
@end

```text A small table with 8 places
key     hash % 8     placed at
"pen"      3            3
"book"     6            6
"lamp"     3            3 is taken -> next try -> 0
```

This explains the facts you have to know:

- **O(1) on average.** Few collisions, so one or two looks are enough.
- **O(n) in the worst case.** All keys could land in the same place. It almost never happens by chance.
- **Keys must not change.** A changed key would have another hash, and you would search in the wrong place. That is why lists cannot be keys.
- **A set or dict needs much more memory than a list.** The table always has empty places.

### Count pairs, not only find one
When the question is "how many pairs", store counts instead of positions:

```python run How many pairs have the sum target?
def count_pairs(nums, target):
    seen, pairs = {}, 0
    for x in nums:
        pairs += seen.get(target - x, 0)     # every earlier partner makes a pair
        seen[x] = seen.get(x, 0) + 1
    return pairs

print(count_pairs([1, 5, 3, 3, 3], 6))
```

### Choose the key so that equal things meet
Grouping is only a question of the key. Two items belong together when they give the same key.

```python run Two groupings with the same code
from collections import defaultdict

def group(items, key):
    groups = defaultdict(list)
    for x in items:
        groups[key(x)].append(x)
    return list(groups.values())

print(group(["eat", "tea", "tan", "ate", "nat"], key=lambda w: tuple(sorted(w))))
print(group([3, 8, 13, 5, 18], key=lambda x: x % 5))
```

@trick Design the key first
Ask: "What is the same for all items of one group?" That is your key. Anagrams share their sorted letters. Points on one line share a slope. Duplicate documents share a hash of their text.
@end

### Worked example 3: Top K Frequent
**Task.** Return the k values that appear most often.

@ladder top_k_frequent

@dry top_k_frequent

## Practise
{{two_sum}} {{contains_duplicate}} {{longest_consecutive}} {{top_k_frequent}}
