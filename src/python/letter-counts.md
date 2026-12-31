title: Count the letters
lead: When the order of the letters does not matter, a table of counts says everything. It turns "compare all words with all words" into one lookup.
---
## The idea
You have two bags of Scrabble tiles. To see if they hold the same tiles, you do not try all orders. You count: three E, two A, one T. Equal counts mean equal bags.

The counts of a text are like a fingerprint. All anagrams have the same one.

```text Three words, one fingerprint
eat   ->  a:1  e:1  t:1
tea   ->  a:1  e:1  t:1
ate   ->  a:1  e:1  t:1
```

## When to use it
- The question says "anagram", "permutation" or "rearrange".
- You look for the first, the most frequent or the only letter.
- You ask whether one text can be built from the letters of another.

## The template
```python Two ways to count
from collections import Counter
count = Counter(s)                       # shortest

count = {}
for c in s:
    count[c] = count.get(c, 0) + 1       # without an import
```

## Worked example 1: are they anagrams?
**Task.** Do `s` and `t` have exactly the same letters?

@ladder valid_anagram

@dry valid_anagram

@trick One table, up and down
You do not need two tables. Count up for the first text and down for the second. If a count would go below zero, the texts are different. With equal lengths, no other check is needed.
@end

## Worked example 2: group the anagrams
**Task.** Put all words with the same letters into one group.

The fingerprint becomes the **key** of a dict. All words with the same key belong together.

@ladder group_anagrams

@dry group_anagrams

@trick A key for each group
"Group things that are equal in some way" always has the same shape: calculate a key, then `groups.setdefault(key, []).append(x)`. The only question is which key. A list cannot be a key, so turn it into a tuple.
@end

```python run Other groups, other keys
from collections import defaultdict

def group(words, key):
    g = defaultdict(list)
    for w in words:
        g[key(w)].append(w)
    return list(g.values())

words = ["abc", "bcd", "acef", "xyz", "az", "ba"]
print(group(words, len))
shift = lambda w: tuple((ord(b) - ord(a)) % 26 for a, b in zip(w, w[1:]))
print(group(words, shift))          # "abc" and "bcd" have the same steps between letters
```

## Worked example 3: the first letter that appears once
**Task.** Return the position of the first letter that appears only once.

You cannot decide while you read the first time, because the same letter may come later. So you read twice.

@ladder first_unique

@dry first_unique

## Can I build it?
**Task.** Can you build the text `note` from the letters of `magazine`? Each letter can be used once.

```python run Enough letters?
from collections import Counter

def can_build(note, magazine):
    have = Counter(magazine)
    for c in note:
        if have[c] == 0:
            return False
        have[c] -= 1
    return True

print(can_build("aab", "baa"), can_build("aab", "ab"))
```

It is the anagram check without the rule about equal lengths.

## Go deeper: two letters that swap roles
**Task.** Can you turn `s` into `t` by replacing each letter with another one, always in the same way? For example "egg" and "add".

One dict is not enough. "badc" and "baba" would pass, although two letters turn into the same one. So check both directions.

```python run Same pattern of letters
def same_pattern(s, t):
    if len(s) != len(t):
        return False
    there, back = {}, {}
    for a, b in zip(s, t):
        if there.setdefault(a, b) != b or back.setdefault(b, a) != a:
            return False
    return True

print(same_pattern("egg", "add"), same_pattern("foo", "bar"), same_pattern("badc", "baba"))
```

`setdefault` stores the partner the first time and returns the stored one later.

## Common mistakes
- **Using a list as a key.** `d[[1, 2]]` raises an error. Use a tuple.
- **Forgetting the length check.** "ab" and "abc" pass if you only look at the letters of the first text.
- **Calling `s.count(c)` in a loop.** Each call reads the whole text: O(n²).
- **`count[c]` without a default.** A normal dict raises an error for a new letter.

## Practise
{{valid_anagram}} {{group_anagrams}} {{first_unique}}
