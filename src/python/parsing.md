title: Read text step by step
lead: Numbers, commands, compressed text: you read from left to right with one index that never goes back. The idea is easy. The points come from clean code and unusual inputs.
---
## The idea
You read a cooking recipe aloud. You see a digit, so you keep reading until the number ends. Then comes a word, and you read until the word ends. At each moment you know what you are reading, and you never jump back.

```python The template
i, n = 0, len(s)
while i < n:
    if s[i].isdigit():
        start = i
        while i < n and s[i].isdigit():     # read the whole number
            i += 1
        number = int(s[start:i])
    else:
        ...                                 # something else
        i += 1
```

**The rule of the loop:** everything before `i` is finished. Every branch must move `i` forward.

@trick Check i < n first
In `while i < n and s[i] == ' '`, the order matters. Python stops at the first false part, so `s[i]` is never read after the end.
@end

## Worked example 1: text to number
**Task.** Read a whole number from the start of a text, with spaces, a sign and letters after it.

@ladder my_atoi

@dry my_atoi

@trick Build a number digit by digit
`value = value * 10 + digit` moves all old digits one place to the left and adds the new one. For another base, use that base: 2 for binary, 26 for the column names of a spreadsheet.
@end

```python run The same idea with other bases
def to_int(s, base):
    value = 0
    for c in s:
        digit = ord(c) - ord('0') if c <= '9' else ord(c) - ord('A') + 10
        value = value * base + digit
    return value

print(to_int("1011", 2), to_int("FF", 16))

column = 0
for c in "AB":                              # spreadsheet column: A = 1, Z = 26, AA = 27
    column = column * 26 + ord(c) - ord('A') + 1
print(column)
```

## Worked example 2: a list of texts as one text
**Task.** Write `encode` and `decode`. The texts can contain any character.

@ladder encode_decode

@dry encode_decode

@trick First the length, then the content
When the reader knows the length, the content can be anything. A separator such as a comma always fails as soon as it appears inside a text.
@end

## Worked example 3: compress in place
**Task.** Replace each run of equal letters with the letter and its count.

@ladder compress

@dry compress

@trick Read a run with two loops
The outer loop starts a run, the inner loop goes to its end. Both use the same `i`, so together they are still O(n). This also avoids the bug that the **last** run gets lost.
@end

## Add two numbers that are text
**Task.** Add two very long numbers that are given as text, without `int` on the whole text. Start at the right, as on paper, and carry the 1.

```python run Addition as in school
def add_strings(a, b):
    i, j, carry, out = len(a) - 1, len(b) - 1, 0, []
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += ord(a[i]) - ord('0')
            i -= 1
        if j >= 0:
            total += ord(b[j]) - ord('0')
            j -= 1
        out.append(chr(total % 10 + ord('0')))
        carry = total // 10
    return ''.join(reversed(out))

print(add_strings("999", "1"), add_strings("0", "0"))
```

`or carry` in the loop condition writes the last 1 of 999 + 1.

## Short ones
### Words in reverse order
@ladder reverse_words

@dry reverse_words

### Roman numbers
@ladder roman_to_int

@dry roman_to_int

And the other way:

@ladder int_to_roman

@dry int_to_roman

## Write lines of equal length
@ladder justify

@dry justify

## A practical one: read log lines
**Task.** Read lines such as `2027-01-01 ERROR db: too slow (1200 ms)`. Return the level, the part and the time.

```python run Parse a log line
import re
LINE = re.compile(r"(\S+) (\w+) (\w+): .*?\((\d+) ms\)")

def parse(line):
    m = LINE.match(line)
    if not m:
        return None                          # never crash on a broken line
    day, level, part, ms = m.groups()
    return {"day": day, "level": level, "part": part, "ms": int(ms)}

print(parse("2027-01-01 ERROR db: too slow (1200 ms)"))
print(parse("broken line"))
```

In a practical round, the question "What should happen with a broken line?" earns points.

## Common mistakes
- **`s[i]` after the end.** Put `i < n` first.
- **A branch that does not move `i`.** The loop never ends.
- **The last run or number is lost.** With a loop over `for c in s`, you must add the last group after the loop.
- **`isdigit()` before `int()`.** It accepts "²". Use `isdecimal()`.

Brackets and nested text, such as `3[a2[c]]`, need a [stack](#st-eval).

## Practise
{{my_atoi}} {{encode_decode}} {{compress}} {{reverse_words}} {{roman_to_int}} {{int_to_roman}} {{justify}}
