title: Sliding window on text
lead: The window you know from arrays, now with letters inside. Three questions cover almost every case: the longest, the shortest, and a fixed size.
---
## The idea
You read a long log through a frame that you can make wider and narrower. The right side takes in new letters, the left side lets old ones go. You never go back, so every letter enters once and leaves at most once: O(n).

The only new part is what you remember about the inside: a set, the last positions, or the counts of letters.

| Question | Grow | Shrink | Measure |
|---|---|---|---|
| **Longest** piece that keeps a rule | always | while the rule is broken | after shrinking |
| **Shortest** piece that has everything | always | while it is complete | before each removal |
| **Fixed size** | always | when it is one too long | when it is full |

@trick When do you measure?
For the longest piece, measure when the window is allowed again, so **after** the inner loop. For the shortest piece, measure while it is still complete, so **inside** the inner loop, before you remove a letter.
@end

## Worked example 1: the longest without a repeat
**Task.** Return the length of the longest piece in which no character appears twice.

@ladder longest_unique

@dry longest_unique

@trick Jump, but never back
`left = last[c] + 1` skips many steps at once. But the old position can lie before the window. So jump only if `last[c] >= left`, or write `left = max(left, last[c] + 1)`.
@end

## Worked example 2: is a permutation inside?
**Task.** Does `text` contain any order of the letters of `word`, without gaps?

Every candidate has the length of `word`, so the window has a fixed size.

@ladder permutation_in_string

@dry permutation_in_string

@trick One number says if everything is there
Keep `missing`: how many needed letters are not in the window. It changes only when a count crosses zero. So you never compare whole tables.
@end

**All places, not only the first.** To return every start of an anagram, do not stop. Add `i - k + 1` to a list each time `missing` is 0.

## Worked example 3: the shortest window with everything
**Task.** Return the shortest piece of `s` that contains all letters of `t`.

@ladder min_window

@dry min_window

@say How to explain this in two sentences
"I grow the window until nothing is missing, then I shrink it from the left as long as it stays complete, and I remember the best one. Each letter enters and leaves once, so it is linear."
@end

## Go deeper
### The longest piece after k changes
**Task.** You may change `k` letters. How long can a piece of one single letter become?

A window is allowed if `length − most frequent count ≤ k`. All letters except the most frequent one must change.

@ladder char_replacement

@dry char_replacement

### All places, not only yes or no
@ladder find_anagrams

@dry find_anagrams

### At most k different characters
The rule is now "the dict has at most `k` keys". So remove a key when its count becomes 0.

```python run Longest piece with at most k different characters
def longest_k(s, k):
    count, left, best = {}, 0, 0
    for right, c in enumerate(s):
        count[c] = count.get(c, 0) + 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]          # or len(count) is wrong
            left += 1
        best = max(best, right - left + 1)
    return best

print(longest_k("eceba", 2), longest_k("aa", 1))
```

@trick Exactly k = at most k minus at most k − 1
"How many pieces have **exactly** k different characters?" A window cannot answer that directly. Count the pieces with at most `k`, then take away those with at most `k - 1`.
@end

## Common mistakes
- **Slicing in every step.** `s[left:right + 1]` copies the window each time. Remember the start and the length.
- **Leaving zeros in the dict.** Then `len(count)` counts letters that are not there.
- **`if` in place of `while`.** For the shortest window, one step is often not enough.
- **Comparing with an old position.** In "abba", the first `a` is already outside.

## Practise
{{longest_unique}} {{permutation_in_string}} {{min_window}} {{char_replacement}} {{find_anagrams}}
