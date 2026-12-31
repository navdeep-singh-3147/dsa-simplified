title: Find a word in a text
lead: Search a word in a long text, find what words have in common, and see why a clever search never reads a letter twice.
---
## The idea
The simple search puts the word at every position and compares. For normal text that is fast, because most positions fail at the first letter. The bad case is a text such as `aaaaaaab`: almost everything fits, and it fails only at the end.

| Method | Worst case | Idea |
|---|---|---|
| Simple | O(n · m) | Try every start |
| Rolling hash | O(n + m) on average | Compare one number in place of m letters |
| KMP | O(n + m) always | Never read a letter of the text twice |

n is the length of the text, m the length of the word.

@say What to say in an AI interview
"In Python I would use `in` or `find`. By hand I would write the simple version, O(n · m), which is fine for normal text. If you want a guarantee, KMP does it in O(n + m)."
@end

## Worked example 1: find the first place
**Task.** Return the first position of `word` in `text`, or -1.

@ladder find_word

@dry find_word

### How the table of KMP works
After reading `abab`, the next letter does not fit. Must you start again? No. The end `ab` is also the beginning of the word. So two letters still fit, and you go on from there.

```text The table for "ababc"
letters read     a    ab    aba    abab    ababc
can stay         0    0     1 (a)  2 (ab)  0
```

For each beginning of the word, the table holds the longest beginning that is also its end.

@trick Beginning that is also the end
This table solves more than searching. If the last value is `v`, and `n - v` divides `n`, then the text repeats a piece of length `n - v`.
@end

### How a rolling hash works
Read a piece as a number, for example with base 256. When the window moves by one letter, take away the first digit, multiply by the base, and add the new digit. That is O(1).

```python run Move the number by one letter
base, mod = 256, 1_000_000_007
def number(s):
    v = 0
    for c in s:
        v = (v * base + ord(c)) % mod
    return v

text, m = "abcd", 3
now = number(text[:m])
moved = ((now - ord(text[0]) * pow(base, m - 1, mod)) * base + ord(text[m])) % mod
print(moved == number("bcd"))
```

Two different pieces can get the same number. So compare the letters when the numbers are equal. Rolling hashes are also used to find **duplicate documents** in training data.

## Worked example 2: the longest common beginning
**Task.** Return the longest beginning that all words share.

@ladder common_prefix

@dry common_prefix

@trick Only the first and the last after sorting
After sorting, the first and the last word are the most different ones. So the common beginning of these two is the common beginning of all. Sorting costs more, but it is a neat second answer.
@end

A shared beginning also matters for cost: a prompt cache can reuse only the part of a prompt that is the same **from the start**.

## Worked example 3: does a piece repeat?
**Task.** Does the text consist of one shorter piece, repeated?

@ladder repeated_pattern

@dry repeated_pattern

@trick Double the text
`s in (s + s)[1:-1]` tests for a repeated piece. And `t in s + s` with equal lengths tests whether `t` is `s`, only rotated: "erbottlewat" is a rotation of "waterbottle".
@end

## Many words at once
If you search the same text for many words of the same length, put all pieces of the text into a set.

```python run Repeated pieces of a fixed length
def repeated(s, size):
    seen, twice = set(), set()
    for i in range(len(s) - size + 1):
        piece = s[i:i + size]
        if piece in seen:
            twice.add(piece)
        seen.add(piece)
    return sorted(twice)

print(repeated("to be or not to be", 5))
```

The cost is O(n · size), because each slice copies `size` letters. For many words that share a beginning, a **trie** is better. It has its own topic later.

## Common mistakes
- **`range(len(text) - len(word))`.** The last start is missing. Add 1.
- **An empty word.** Ask what to return. Python says 0.
- **`w[i]` before the length check.** A shorter word raises an error.
- **Trusting equal hashes.** Always compare the letters too.

## Practise
{{find_word}} {{common_prefix}} {{repeated_pattern}}
