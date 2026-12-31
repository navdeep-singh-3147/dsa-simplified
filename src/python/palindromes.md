title: Palindromes
lead: A palindrome reads the same in both directions. Checking one needs two pointers. Finding one needs the opposite: start in the middle and grow.
---
## The idea
Fold a paper strip with the word "level" in the middle. Every letter lies on an equal one. There are two ways to use this:

| Question | Direction | Cost |
|---|---|---|
| Is this text a palindrome? | From both ends inwards | O(n) |
| Where is a palindrome inside? | From each middle outwards | O(n²) |

```text Two kinds of middle
r a c e c a r        a b b a
      ^                 ^
  one letter      between two letters
```

@trick Two kinds of middle
A palindrome with an odd length has a letter in the middle, one with an even length has a gap. Start with `(i, i)` and with `(i, i + 1)`. Forgetting the second one is the most common mistake here.
@end

## Worked example 1: is it a palindrome?
**Task.** Ignore signs, spaces and capital letters.

@ladder valid_palindrome

@dry valid_palindrome

## Worked example 2: the longest one inside
**Task.** Return the longest piece without gaps that is a palindrome.

@ladder longest_palindrome

@dry longest_palindrome

@trick One step too far
When the loop stops, `l` and `r` stand on letters that do not fit. So the palindrome is `s[l + 1:r]` and its length is `r - l - 1`.
@end

## Worked example 3: count them
**Task.** How many pieces are palindromes?

@ladder count_palindromes

@dry count_palindromes

## With one mistake allowed
**Task.** Can the text become a palindrome if you delete at most one letter?

Walk inwards as usual. At the first difference, one of the two letters must go. Try both. After that, no mistake is allowed.

```python run Delete at most one letter
def almost(s):
    def plain(l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return plain(l + 1, r) or plain(l, r - 1)
        l += 1
        r -= 1
    return True

print(almost("abca"), almost("abc"), almost("deeee"))
```

You branch only once, so it stays O(n).

## Can the letters form a palindrome?
Here the order does not matter, so [count the letters](#letter-counts). Every letter needs a partner on the other side. Only one may stand alone in the middle.

```python run Rearranged into a palindrome
from collections import Counter

def can_form(s):
    return sum(n % 2 for n in Counter(s).values()) <= 1

print(can_form("carrace"), can_form("daily"))
```

## Common mistakes
- **Only odd lengths.** "abba" has no letter in the middle.
- **Checking the borders too late.** `s[l] == s[r]` before `l >= 0`: with `l = -1`, Python reads the last letter and gives no error.
- **A sliding window.** It does not work here: a piece that is no palindrome can become one when it grows.
- **`s == s[::-1]` in a loop over all pieces.** That is O(n³).

## Practise
{{valid_palindrome}} {{longest_palindrome}} {{count_palindromes}}
