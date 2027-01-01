title: All bit, math and random tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Code in one line each
| Job | The line |
|---|---|
| [Is bit i on?](#bi-basics) | `x >> i & 1` |
| [Remove the lowest 1](#bi-basics) | `x & (x - 1)` |
| [Only the lowest 1](#bi-basics) | `x & -x` |
| [Power of two](#bi-basics) | `x > 0 and x & (x - 1) == 0` |
| [Who is alone?](#bi-xor) | XOR of everything |
| [Who is missing?](#bi-xor) | XOR of all places and all values |
| [gcd](#bi-math) | `while b: a, b = b, a % b` |
| [Fast power](#bi-math) | Square x, halve n, multiply at each 1 |
| [Sieve](#bi-math) | Cross out from p · p on, for p up to √n |
| [Last digit, rest](#bi-math) | `x, d = divmod(x, 10)` |
| [Sample from a stream](#bi-random) | `j = randrange(n)`, take it if `j < k` |
| [Shuffle](#bi-random) | Swap i with a random place from i to the end |
| [Not fair? Try again](#bi-random) | Rejection sampling |
| [A stable split](#bi-random) | Hash of the id modulo 1000 |

## Every trick
@@TRICKS Bits, math and random@@

## Before you say "done"
1. 0, 1 and negative numbers?
2. Does the task say 32 bits? Then use a mask in Python.
3. Random: can you say in one sentence why it is fair?
