title: Small math tools
lead: Digits, divisors, primes, powers and big numbers. Six short programs that appear as warm-up questions.
---
## Digits
`% 10` gives the last digit, `// 10` removes it. `divmod` does both. Push a digit into a new number with `out * 10 + d`.

```python run Is the number a palindrome, without text?
def palindrome(x):
    if x < 0 or (x % 10 == 0 and x):
        return False
    half = 0
    while x > half:                      # turn around only the second half
        x, d = divmod(x, 10)
        half = half * 10 + d
    return x in (half, half // 10)       # // 10: the middle digit of an odd length

print(palindrome(1221), palindrome(12321), palindrome(123))
```

@ladder reverse_integer

@dry reverse_integer

### A rule that repeats
@ladder happy_number

@dry happy_number

@trick A rule from number to number is a linked list
So [slow and fast](#ll-fast) finds a circle without any memory.
@end

### Another base
Columns in a spreadsheet: A, B, ..., Z, AA, AB. It is base 26, but without a zero. So subtract 1 first in each step.

```python run 28 is AB
def column(n):
    out = ""
    while n:
        n, r = divmod(n - 1, 26)         # the - 1 is the whole trick
        out = chr(65 + r) + out
    return out

print(column(1), column(26), column(28), column(701))
```

## Divisors
The greatest common divisor (gcd) with the algorithm of Euclid: replace the pair (a, b) by (b, a % b) until b is 0. It takes O(log) steps. The least common multiple is `a * b // gcd(a, b)`.

```python run gcd, and where you need it
from math import gcd
from functools import reduce

def my_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

print(my_gcd(48, 18), 4 * 6 // gcd(4, 6), reduce(gcd, [12, 18, 30]))

def simplify(w, h):                      # 1920 x 1080 is 16:9
    g = gcd(w, h)
    return f"{w // g}:{h // g}"
print(simplify(1920, 1080))
```

Typical uses: simplify fractions, the slope of a line as an exact key (`dy // g, dx // g`, never as a float), rotating a list in circles.

## Primes
To test one number, try all divisors up to its square root: O(√n). For **all** primes up to n, use a sieve.

@ladder count_primes

@dry count_primes

@trick Turn the question around
Not "who divides this number?", but "whom does this prime cross out?". The same turn makes counting divisors of all numbers fast.
@end

## Fast powers
@ladder fast_power

@dry fast_power

### The same trick for matrices
Each step of Fibonacci is a multiplication with one matrix. So step number n is a **power** of this matrix, in log n steps. Markov chains work in the same way.

```python run Fibonacci number 90 in 7 steps
def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]

def fibonacci(n):
    out, m = [[1, 0], [0, 1]], [[1, 1], [1, 0]]
    while n:
        if n & 1:
            out = multiply(out, m)
        m, n = multiply(m, m), n >> 1
    return out[0][1]

print([fibonacci(i) for i in range(10)], fibonacci(90))
```

## Large numbers as text
@ladder multiply_strings

@dry multiply_strings

## How many ways?
| You want | Formula | In Python |
|---|---|---|
| Orders of n things | n! | `math.factorial(n)` |
| Choose k of n | n! / (k! · (n − k)!) | `math.comb(n, k)` |
| Ways through a grid, right and down | choose the downs | `comb(r + c - 2, r - 1)` |
| Valid brackets with n pairs | Catalan number | `comb(2 * n, n) // (n + 1)` |

Each number of Pascal's triangle is the sum of the two above it. That is dynamic programming, and it avoids large factorials.

```python run Pascal's triangle
row = [1]
for _ in range(5):
    print(row, end=" ")
    row = [a + b for a, b in zip([0] + row, row + [0])]
```

## Common mistakes
- **Negative numbers.** `-7 // 2` is −4 in Python and −3 in most other languages.
- **Floats as keys.** `0.1 + 0.2 == 0.3` is False. Use whole numbers or `math.isclose`.
- **Overflow.** Python has none, but say that you know it: NumPy and other languages do.
- **`int(x ** 0.5)`** for very large x. Use `math.isqrt(x)`.

## Practise
{{fast_power}} {{count_primes}} {{happy_number}} {{reverse_integer}} {{multiply_strings}} {{sqrt_int}}
