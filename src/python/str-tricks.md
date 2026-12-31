title: All string tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Count letters](#letter-counts) | Equal counts mean equal letters. Counts as a tuple are a key | O(n), O(1) for a to z |
| [Palindrome, yes or no](#palindromes) | Two pointers inwards | O(n), O(1) |
| [Palindrome inside](#palindromes) | Grow from 2n − 1 middles | O(n²), O(1) |
| [Longest window](#string-window) | Shrink while the rule is broken, then measure | O(n) |
| [Shortest window](#string-window) | While it is complete: measure, then shrink | O(n) |
| [Read step by step](#parsing) | One index that only moves forward | O(n) |
| [Find a word](#matching) | Simple O(n · m), KMP O(n + m) | see left |

## Every trick
@@TRICKS Strings@@

## Code to write without thinking
```python Lines that save time
count[c] = count.get(c, 0) + 1                # count a letter
place = ord(c) - ord('a')                     # 0 to 25
parts.append(x); result = ''.join(parts)      # build a text
words = s.split()                             # no empty words
clean = [c.lower() for c in s if c.isalnum()] # only what counts
value = value * 10 + int(c)                   # read a number
groups.setdefault(key, []).append(word)       # group by a key
for a, b in zip(s, s[1:]): ...                # neighbours
```

## Before you say "done"
1. Does it work with an empty text and with one character?
2. Did you ask about capital letters, spaces and signs?
3. Is there a slice or a `+=` inside a loop?
4. Is the last word, run or number included?
5. Did you say the space, and that 26 letters are O(1)?
