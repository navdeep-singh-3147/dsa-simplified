title: Match pairs
lead: The last thing that was opened must be closed first. A stack keeps exactly this order.
---
## The idea
You open a box, and inside it another box. You cannot close the outer box before the inner one. So when something closes, it always belongs to the **last** thing that was opened. That one is on top of the stack.

## The template
```python Match pairs
stack = []
for c in text:
    if c opens something:
        stack.append(c)
    elif not stack or stack.pop() does not fit c:
        return False
return not stack            # nothing may stay open
```

Three ways to fail, and each one is a hidden test: the wrong kind `([)]`, nothing open `]`, and something left open `((`.

## Worked example 1: valid brackets
@ladder valid_parentheses

@dry valid_parentheses

@trick Put the closing one on the stack
In place of `(`, push the `)` that you wait for. Then the check is only `stack.pop() != c`. The next example does it.
@end

## Worked example 2: close a cut-off JSON text
**Task.** A language model hit its token limit in the middle of a JSON answer. Find the characters that close it.

This is real work for AI teams. During streaming, the interface wants to show the fields that are already there. So after each new piece, the code closes the text and parses it.

@ladder close_json

@dry close_json

```python run Use it on a stream
import json

def missing(text):
    stack, in_string, i = [], False, 0
    while i < len(text):
        c = text[i]
        if in_string:
            if c == "\\":
                i += 1
            elif c == '"':
                in_string = False
        elif c == '"':
            in_string = True
        elif c in "[{":
            stack.append("]" if c == "[" else "}")
        elif c in "]}":
            stack.pop()
        i += 1
    return ('"' if in_string else "") + "".join(reversed(stack))

text, last = "", None
for piece in ['{"city": "Par', 'is", "days"', ': [1, 2', ', 3]}']:
    text += piece
    try:
        last = json.loads(text + missing(text))
    except ValueError:
        pass                        # not readable yet: keep the last good one
    print(last)
```

## Worked example 3: shorten a path
@ladder simplify_path

@dry simplify_path

## Worked example 4: repair the brackets
Store **places** in place of brackets. Then you know not only that something is wrong, but where.

@ladder min_remove

@dry min_remove

## Worked example 5: collisions
Two things that meet are also a pair: the last one that flies right, and the new one that flies left.

@ladder asteroids

@dry asteroids

## Go deeper: the longest valid part
@ladder longest_valid

@dry longest_valid

@trick A guard at the bottom
Start the stack with −1, the "place before the text". Then `i - stack[-1]` is always a length, and there is no special case for an empty stack.
@end

## Go deeper: only one kind of bracket
If there is only `(` and `)`, you do not need a stack. A counter is enough: plus 1, minus 1, never below 0, and 0 at the end. This is O(1) space. With several kinds, a counter for each kind is **wrong**: `([)]` would pass.

### A star that can be anything
Keep a range in place of one number.

@ladder paren_star

@dry paren_star

## Common mistakes
- **`stack.pop()` on an empty stack.** Check `not stack` first.
- **`return True` at the end.** It must be `return not stack`.
- **Counting brackets inside strings** in JSON or code.

## Practise
{{valid_parentheses}} {{close_json}} {{simplify_path}} {{min_remove}} {{asteroids}} {{longest_valid}} {{paren_star}}
