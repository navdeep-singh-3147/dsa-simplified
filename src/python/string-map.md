title: Which pattern do I use?
lead: Most string problems are array problems in other clothes. Four questions lead you to the right tool.
---
## Ask these questions, from top to bottom
@pic string-chooser

## Clue words
| Words in the question | First idea |
|---|---|
| "anagram", "same letters", "rearrange" | [Count the letters](#letter-counts) |
| "group words that ..." | A dict with a [key for each group](#letter-counts) |
| "longest substring without / with at most" | [Window that grows and shrinks](#string-window) |
| "shortest substring that contains" | [Window that shrinks while it is complete](#string-window) |
| "contains a permutation of" | [Window with a fixed size](#string-window) |
| "palindrome", yes or no | [Two pointers](#palindromes) |
| "longest palindrome", "how many palindromes" | [Grow from the middle](#palindromes) |
| "convert", "parse", "compress", "encode" | [Read step by step](#parsing) |
| "find the first occurrence", "prefix" | [Find a word](#matching) |
| "tokenize", "stop sequence", "n-grams" | [Text code for AI roles](#text-ai) |

## Substring or subsequence?
One word in the question decides the whole solution.

```text In "abcde"
bcd   substring     a piece without gaps
ace   subsequence   gaps are allowed, but the order stays
eca   neither       the order is different
```

- **Substring:** think of a window or of a middle.
- **Subsequence:** think of two pointers. For "longest common subsequence" you need dynamic programming, which is a later topic.

```python run Is s a subsequence of t?
def is_subsequence(s, t):
    i = 0
    for c in t:
        if i < len(s) and c == s[i]:
            i += 1                # found the next letter that we need
    return i == len(s)

print(is_subsequence("ace", "abcde"), is_subsequence("eca", "abcde"))
```

## Ask the interviewer
| Ask | Because |
|---|---|
| Which characters can appear? | For a to z, a list of 26 numbers is enough, and the space is O(1) |
| Are capital and small letters different? | You may have to call `lower()` first |
| Do spaces and signs count? | You may have to skip them |
| Can the text be empty? | `s[0]` would fail |
| How long can it be? | For 1,000 characters O(n²) is fine, for a million it is not |

@trick "Only small letters" makes the space O(1)
A dict of letters has at most 26 entries, however long the text is. So its space is O(1). Say the reason, because many people answer O(n) here.
@end

## Two pairs that people mix up
### Window or count?
Both use letter counts. If the letters may stand anywhere, count once. If they must stand next to each other, move a window.

### Window or middle?
A window works when a longer piece cannot repair a broken rule. "No repeated letter" is such a rule. "Is a palindrome" is not: "ab" is none, but "aba" is one. So palindromes need the middle.
