title: How Python strings work
lead: A string is a list of characters that can never change. This one rule explains the slow loops, the need for join, and why strings are good dict keys.
---
## A string is an array that cannot change
You can read a string like a list: `s[0]`, `s[-1]`, `s[2:5]`, `len(s)`, `for c in s`. But you cannot write into it.

```python run Reading works, writing does not
s = "token"
print(s[0], s[-1], s[1:4], len(s), "ok" in s)

try:
    s[0] = "T"
except TypeError as e:
    print("error:", e)

print("T" + s[1:])          # build a new string instead
```

This is called **immutable**: every "change" builds a new string. So a method such as `s.upper()` returns a new one, and `s` stays as it was.

@trick The result of a string method must be stored
`s.strip()` alone does nothing visible. Write `s = s.strip()`. The same holds for `replace`, `lower` and `upper`.
@end

## What each operation costs
| Operation | Example | Cost | Why |
|---|---|---|---|
| Read one character | `s[i]` | O(1) | The place is calculated |
| Length | `len(s)` | O(1) | Python stores it |
| Slice | `s[i:j]` | O(j − i) | Copies that part |
| Join two strings | `s + t` | O(n + m) | Copies both |
| Join many pieces | `''.join(parts)` | O(total length) | Copies each piece once |
| Compare | `s == t` | O(n) | Up to the first difference |
| Search | `t in s`, `s.find(t)` | O(n) in normal text | Reads from the left |
| Split, replace, lower | `s.split()` | O(n) | Reads everything once |
| Use as a dict key | `d[s]` | O(n) the first time | The hash reads the whole string, then it is remembered |

**Slices are the hidden cost.** A slice inside a loop turns O(n) into O(n²).

## Never build a string with += in a loop
Each `+=` may copy everything that you have so far: 1 + 2 + 3 + ... + n characters, which is O(n²). Collect the pieces in a list and join them once.

```python run Collect, then join
def squares(n):
    parts = []
    for i in range(n):
        parts.append(str(i * i))
    return ",".join(parts)          # one copy at the end

print(squares(6))
```

Standard Python can sometimes make `+=` fast behind the scenes. Do not rely on it. In an interview, say "I collect in a list, because strings cannot change".

@say If they ask "Why not just add to the string?"
"A string cannot change, so each addition copies the whole text so far. That is O(n²) in the worst case. With a list and one join at the end it is O(n)."
@end

## Change characters: go through a list
```python run Change in place, then go back
chars = list("hello")
chars[0] = "J"
chars[1], chars[4] = chars[4], chars[1]
print("".join(chars))
```

When a problem says "in place" for text, it gives you a **list of characters**, because a string cannot be changed at all.

## Characters are numbers
Every character has a number. `ord` gives it, `chr` turns it back. The letters a to z follow each other, so you can calculate with them.

```python run ord and chr
print(ord("a"), ord("b"), chr(99))
print(ord("e") - ord("a"))                       # place in the alphabet, from 0
print(chr((ord("z") - ord("a") + 1) % 26 + ord("a")))     # after z comes a

count = [0] * 26                                  # one place for each letter
for c in "banana":
    count[ord(c) - ord("a")] += 1
print(count[:3], count[13])
```

A list of 26 numbers is a small table with O(1) access. It works only for a to z. For other characters, use a dict.

## Compare strings
Strings are compared letter by letter, as in a dictionary, but by the **number** of each character. All capital letters come before all small ones.

```python run Order of strings
print("apple" < "banana", "Zebra" < "apple", "10" < "9")
print(sorted(["b", "B", "a"]), sorted(["b", "B", "a"], key=str.lower))
```

`"10" < "9"` is true, because `"1"` comes before `"9"`. To sort numbers that are stored as text, use `key=int`.

## Characters, bytes and tokens
A language model does not see characters. This matters in AI interviews:

```python run One text, three lengths
s = "naïve 🙂"
print(len(s), "characters")
print(len(s.encode("utf-8")), "bytes")
print(list("ï".encode("utf-8")))
```

- **Characters** are what `len(s)` counts.
- **Bytes** are what a file or network sends. Simple English letters need 1 byte, others 2 to 4.
- **Tokens** are the pieces that a tokenizer makes. [Text code for AI roles](#text-ai) builds one.

If you cut bytes at a fixed length, you can cut a character in half. Then `decode` fails.

## Common mistakes
- **`s[0] = 'x'`.** Strings cannot change. Use a list.
- **Forgetting the result.** `s.lower()` returns a new string.
- **`is` in place of `==`.** `is` asks for the same object, `==` for the same text.
- **`s.split(" ")` with double spaces.** It returns empty strings. `s.split()` does not.

## Check yourself
Open the [code drills for strings](#str-drills) and do the kind "Predict".
