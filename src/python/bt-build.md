title: Build it step by step
lead: Add only what is allowed. Then every finished result is correct, and you never have to check it.
---
## The idea
Write a sentence, but choose each word only from those that are correct at this place. At the end the sentence is correct by itself. This is much faster than writing all possible sentences and throwing away the wrong ones.

## Worked example 1: valid brackets
@ladder generate_parentheses

@dry generate_parentheses

@trick Ask when a step is allowed
Turn the rule for the **whole** text into a rule for **one step**. "Equal numbers and never negative" becomes: `(` while fewer than n are used, `)` while something is open.
@end

## Worked example 2: cut a text
@ladder palindrome_partition

@dry palindrome_partition

@trick First part, then the rest
For every task "split this text into parts that are ...", choose the end of the first part, check it, and call yourself with the rest.
@end

## Go deeper: split into known words
**Task.** Return all ways to split a text into words of a dictionary. Many branches come to the same position. So remember the result for each position. This is the bridge to dynamic programming.

```python run All ways to split, with a memory
from functools import cache

def sentences(text, words):
    @cache
    def go(i):
        if i == len(text):
            return [""]
        out = []
        for w in words:
            if text.startswith(w, i):
                for rest in go(i + len(w)):
                    out.append((w + " " + rest).strip())
        return out
    return go(0)

print(sentences("catsanddog", ("cat", "cats", "and", "sand", "dog")))
```

@trick @cache on the inner function
If the same state is reached on several ways, and the result depends only on the state, one line makes it fast. The arguments must be numbers, texts or tuples, no lists.
@end

## Common mistakes
- **Checking the finished result** in place of each step.
- **`range(start, len(s))`** for the end of a part. The end must be able to reach `len(s)`.
- **Forgetting the last part.**

## Practise
{{generate_parentheses}} {{palindrome_partition}}
