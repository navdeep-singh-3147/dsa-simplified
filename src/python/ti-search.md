title: Search with unknown letters
lead: A known letter follows one path. An unknown one tries them all. This is recursion on a trie.
---
## The idea
In a crossword you know `b . d`. You look under B. For the second letter you try every possible one, and for each you check whether a D follows. Branches that do not exist are never visited.

## Worked example: a dot for any letter
@ladder word_dictionary

@dry word_dictionary

@trick any stops at the first success
`any(f(x) for x in ...)` stops as soon as one call returns True. With a list in the brackets, `any([f(x) for x in ...])`, all calls run first.
@end

## Go deeper: one wrong letter
**Task.** Is there a stored word that differs from the text in exactly one letter? Carry the number of allowed changes along. This is the start of a spell checker.

```python run Words with at most k wrong letters
def insert(root, word):
    for c in word:
        root = root.setdefault(c, {})
    root["$"] = word

def close(node, text, k, i=0):
    """All stored words of the same length with at most k different letters."""
    if i == len(text):
        return [node["$"]] if "$" in node else []
    out = []
    for c, child in node.items():
        if c != "$" and (c == text[i] or k > 0):
            out += close(child, text, k - (c != text[i]), i + 1)
    return out

root = {}
for w in ["cat", "car", "dog", "cut", "dot"]:
    insert(root, w)
print(close(root, "cat", 1))
```

The trie saves work here, because all words with the same wrong beginning are cut off together.

## Worked example 2: many words in one grid
@ladder word_search_many

@dry word_search_many

@trick Walk through both at the same time
One step in the grid is one step in the trie. If the trie has no such child, all words are ruled out at once. Use the same idea for a list of bad words in a text, or for commands while typing.
@end

## Worked example 3: a trie of bits
@ladder max_xor

@dry max_xor

## Common mistakes
- **Going into the mark** as if it were a letter. Skip `"$"`.
- **Returning True at the end of the pattern** without checking the mark.
- **Saying O(m)** for patterns with dots. The worst case visits the whole trie.

## Practise
{{word_dictionary}} {{word_search_many}} {{max_xor}}
