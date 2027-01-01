title: How bits work
lead: A number is a row of switches. Six operators, five tricks, and you can answer every bit question for an ML role.
---
## The idea
Think of a row of light switches. Each one counts twice as much as the one on its right: 1, 2, 4, 8, 16. The number 13 means that the switches 8, 4 and 1 are on.

```text 13 in binary
value   16   8   4   2   1
switch   0   1   1   0   1        8 + 4 + 1 = 13
bit      4   3   2   1   0        bits are counted from the right, from 0
```

## The six operators
| Operator | Name | Each bit is 1 if ... | Example |
|---|---|---|---|
| `a & b` | And | both are 1 | `6 & 3 = 2` |
| `a \| b` | Or | at least one is 1 | `6 \| 3 = 7` |
| `a ^ b` | Xor | they are **different** | `6 ^ 3 = 5` |
| `~a` | Not | it was 0. Always −a − 1 | `~5 = -6` |
| `a << k` | Shift left | Times 2ᵏ | `3 << 2 = 12` |
| `a >> k` | Shift right | Divided by 2ᵏ, rounded down | `13 >> 1 = 6` |

```python run See it
a, b = 6, 3
for name, x in (("a", a), ("b", b), ("a & b", a & b), ("a | b", a | b), ("a ^ b", a ^ b), ("a << 1", a << 1)):
    print(f"{name:7}{x:04b}  {x}")
print(int("1101", 2), bin(13), (13).bit_count(), (13).bit_length())
```

## Work with one bit
| You want | Code |
|---|---|
| Is bit i on? | `x >> i & 1` |
| Switch bit i on | `x \| 1 << i` |
| Switch bit i off | `x & ~(1 << i)` |
| Change bit i | `x ^ 1 << i` |

## Five tricks
| Trick | Gives | Use it to |
|---|---|---|
| `x & 1` | The last bit | Is x odd? |
| `x & (x - 1)` | x without its lowest 1 | Count the ones, test for a power of two |
| `x & -x` | Only the lowest 1 | [Fenwick tree](#tr-range), divide into two groups |
| `x ^ x = 0`, `x ^ 0 = x` | Pairs disappear | [XOR problems](#bi-xor) |
| `(1 << n) - 1` | n ones | "All n things", masks |

```python run Why does x & (x - 1) remove the lowest 1?
x = 0b10100
print(f"x      {x:05b}")
print(f"x - 1  {x - 1:05b}")           # the lowest 1 becomes 0, everything to the right becomes 1
print(f"both   {x & (x - 1):05b}")
```

@trick Write the numbers below each other
For every bit question, write two small examples in binary, one below the other. The pattern is often visible at once.
@end

## Worked example 1: count the ones
@ladder count_bits

@dry count_bits

## Worked example 2: reverse the bits
@ladder reverse_bits

@dry reverse_bits

## Worked example 3: add without plus
@ladder add_bits

@dry add_bits

## A set as a number
With n things, a number from 0 to 2ⁿ − 1 is one subset. This gives [all subsets](#bt-basics) without recursion, and the states for [dynamic programming over sets](#dp-more).

```python run All subsets with two loops
items = ["a", "b", "c"]
print(["".join(x for i, x in enumerate(items) if mask >> i & 1) for mask in range(8)])
```

## Python is different
@note Numbers without a fixed size
In Java or C++, a number has 32 or 64 bits, and it overflows. In Python, it grows as needed. So a negative number has endlessly many ones on the left. If a task says "32 bits", cut with `x & 0xFFFFFFFF`.
@end

## Where you meet bits in ML
- **Masks** of attention and padding, packed to save memory.
- **Quantization:** weights with 8 or 4 bits. Two 4-bit numbers fit into one byte.
- **Binary embeddings:** one bit for each dimension. The distance is `(a ^ b).bit_count()`, which is extremely fast.
- **Bloom filters:** "have I seen this text before?" with a few bits for each item.

```python run Binary embeddings: Hamming distance
def pack(vector):
    return sum((v > 0) << i for i, v in enumerate(vector))      # only the signs

docs = {"cat": [0.9, -0.2, 0.4, 0.1], "car": [-0.3, 0.8, 0.2, -0.5]}
query = pack([0.7, -0.1, 0.2, 0.3])
print({name: (query ^ pack(v)).bit_count() for name, v in docs.items()})
```

## Common mistakes
- **Missing brackets.** In Python, `x & 1 == 0` means `(x & 1) == 0`. In C and Java it means `x & (1 == 0)`. Write the brackets always.
- **`^` is not a power.** `2 ^ 3` is 1. The power is `2 ** 3`.
- **Counting bits from the left.** Bit 0 is on the right.

## Practise
{{count_bits}} {{reverse_bits}} {{add_bits}} {{max_xor}}
