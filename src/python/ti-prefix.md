title: Work with beginnings
lead: While you walk down, every node is a beginning. So you can stop early, or find a ready answer there.
---
## The idea
Somebody tells you a phone number digit by digit. After each digit, you can already say which region it is, or that no such number exists. You do not have to wait for the end.

## The template
```python Walk down and decide at each step
node = trie
for c in word:
    if c not in node:
        return NOTHING FITS
    node = node[c]
    if "$" in node:              # a stored word ends here
        return node["$"]         # shortest: stop.  longest: remember it and go on
```

@trick Shortest or longest match
For the **shortest** match, return at the first mark. For the **longest**, store the mark in a variable and go on until the path ends.
@end

## Worked example 1: replace words by their root
@ladder replace_words

@dry replace_words

@trick Store the answer at the mark
In place of `True`, store the word itself, its number or its price: `node["$"] = word`. Then you have the result at once.
@end

## Worked example 2: suggestions while typing
@ladder autocomplete

@dry autocomplete

@say How real autocomplete differs
"In production, each node keeps the top results sorted by popularity, and not by name. The counts are updated by a batch job, not at every search. Popular beginnings are cached. And because the trie can be large, it is split by the first letters over several servers."
@end

## Common mistakes
- **Checking the mark before the step down.** Then you look at the node before the letter.
- **Building slices** `word[:i]` in the loop. That brings back O(m²).
- **Not handling "nothing fits any more"** for the remaining letters.

## Practise
{{replace_words}} {{autocomplete}} {{common_prefix}}
