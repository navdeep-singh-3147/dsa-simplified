title: Python tricks for text
lead: Short tools that save minutes in an interview, each with the trap that belongs to it.
---
## Clean and split
```python run Split, strip and join
line = "  user_42 ,  click , 2027-01-01  "
print(line.split(","))
print([p.strip() for p in line.split(",")])
print("a  b   c".split(), "a  b".split(" "))
print("key=value=more".split("=", 1))            # split only once
print("one\ntwo\n".splitlines())
print(" | ".join(["a", "b", "c"]))
```

@trick split() and split(" ") are different
Without an argument, `split()` cuts at any run of spaces and drops the empty parts. `split(" ")` cuts at each single space and keeps empty strings.
@end

`join` needs strings. For numbers, write `",".join(map(str, nums))`.

## Turn around
```python run Three ways to reverse
s = "stream"
print(s[::-1])
print("".join(reversed(s)))
print(s == s[::-1])              # palindrome test in one line
```

`s[::-1]` builds a new string, so it needs O(n) space. Say this before the interviewer asks for O(1) space.

## Count letters
```python run Counter
from collections import Counter
c = Counter("mississippi")
print(c.most_common(2))
print(c["z"])                                 # 0, no error
print(Counter("listen") == Counter("silent"))
print(Counter("aabbc") - Counter("ab"))       # what is left
print(not Counter("ab") - Counter("aabbc"))   # is "ab" contained?
```

@trick Is one text contained in the letters of another?
`not Counter(small) - Counter(large)` is true when nothing of `small` is missing. Subtracting drops zero and negative counts.
@end

## What kind of character is it?
| Test | True for |
|---|---|
| `c.isalpha()` | Letters, also é and ß |
| `c.isdigit()` | Digits, also ² |
| `c.isalnum()` | Letters and digits |
| `c.isspace()` | Space, tab, new line |
| `c.isupper()` | Capital letters |
| `c in "aeiou"` | Vowels. Fast, because the text is short |

```python run A trap with digits
print("²".isdigit(), "²".isdecimal())
print("0" <= "7" <= "9", "0" <= "²" <= "9")
```

If you call `int(c)` afterwards, use `isdecimal()` or compare with `"0"` and `"9"`.

## Find
```python run find, index, startswith
s = "error: disk full, error: retry"
print(s.find("error"), s.find("error", 1), s.find("warn"))
print(s.count("error"))
print(s.startswith(("error", "fatal")))         # a tuple means "one of these"
print(s.partition(": "))
```

@trick find returns -1, and -1 is true
`if s.find("x"):` is wrong twice: it fails when `x` is at position 0, and it succeeds when `x` is missing. Write `if "x" in s:`.
@end

`index` does the same as `find`, but raises an error when nothing is found.

## Replace many characters at once
```python run translate
table = str.maketrans("0OIl", "ooll", ".,!?")        # from, to, delete
print("Hell0, W0rId!".translate(table))

s = "a-b_c d"
print("".join(c for c in s if c.isalnum()))
```

`translate` goes through the text once, however many characters you replace. A chain of `replace` calls goes through it each time.

## Format
```python run f-strings
name, score, n = "recall@5", 0.87654, 7
print(f"{name:>10} {score:.2f} {score:.0%} {n:03d} {1234567:,}")
print(f"{n=}, {n:b}")                 # name and value, binary
```

## Regular expressions, the five you need
```python run re in five lines
import re
t = "Order 66 shipped on 2027-01-15, order 7 is late."
print(re.findall(r"\d+", t))
print(re.search(r"(\d{4})-(\d{2})-(\d{2})", t).groups())
print(re.sub(r"\s+", " ", "too   many    spaces"))
print(re.split(r"[,;]\s*", "a, b;c"))
print(re.findall(r"[a-z]+|\d+", "abc12de3"))
```

@trick Show the pattern, then offer the loop
In a practical round, a regular expression is often the right tool. In a classic round, the interviewer usually wants to see the loop. Ask: "May I use re, or shall I read it step by step?"
@end

`re.match` looks only at the start of the text, `re.search` everywhere.

## Sort words
```python run Keys for sorting
words = ["pear", "fig", "apple", "kiwi"]
print(sorted(words, key=len))
print(sorted(words, key=lambda w: (-len(w), w)))      # long first, then a to z
print("".join(sorted("banana")))
print(["file10", "file2"] == sorted(["file10", "file2"]))    # as text, 10 comes before 2
```

## Practise
{{valid_anagram}} {{first_unique}} {{reverse_words}}
