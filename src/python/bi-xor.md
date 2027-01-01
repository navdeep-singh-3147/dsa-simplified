title: XOR puzzles
lead: Two equal numbers cancel each other. This one fact solves a small family of questions with O(1) memory.
---
## The idea
At a dance, everybody comes as a pair. At the end, pairs leave together. Who is still there came alone. XOR lets the pairs leave, in whatever order they came.

| Rule | Meaning |
|---|---|
| `a ^ a = 0` | A pair disappears |
| `a ^ 0 = a` | Nothing changes |
| `a ^ b = b ^ a` | The order does not matter |
| `a ^ b ^ b = a` | XOR is its own way back |

## Worked example 1: who is alone?
@ladder single_number

@dry single_number

## Worked example 2: who is missing?
@ladder missing_number

@dry missing_number

@trick Make pairs yourself
If there are no pairs, add the numbers that **should** be there. Everything that is there then appears twice, and only the missing one is left. The same works for a repeated number.
@end

## Worked example 3: two are alone
@ladder two_singles

@dry two_singles

@trick One difference divides the problem
Find one property in which the two answers differ. Then split the input by it, and each half has only one answer. This works far beyond bits.
@end

## Worked example 4: triples
@ladder single_thrice

@dry single_thrice

## XOR over a part of a list
XOR has a way back, so [prefix sums](#prefix-sums) work with it too: the XOR of places i to j − 1 is `p[j] ^ p[i]`.

```python run How many parts have the XOR k?
from collections import Counter

def parts_with_xor(nums, k):
    seen, now, count = Counter({0: 1}), 0, 0
    for x in nums:
        now ^= x
        count += seen[now ^ k]           # which beginning gives k together with this one?
        seen[now] += 1
    return count

print(parts_with_xor([4, 2, 2, 6, 4], 6))
```

@say When you see "O(1) memory" and "appears twice"
"Pairs cancel with XOR. Let me check the condition: all others appear an even number of times. Yes, so the XOR of everything is the answer."
@end

## Common mistakes
- **XOR for triples.** It works only for an even count.
- **Starting at the first number** and then using it again in the loop. Start at 0.
- **Using it when several different numbers are missing.** Then you need more than one bit of information.

## Practise
{{single_number}} {{missing_number}} {{two_singles}} {{single_thrice}} {{max_xor}}
