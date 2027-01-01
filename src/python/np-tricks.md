title: All NumPy tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| You want | Code |
|---|---|
| [One value per row](#numpy) | `x.sum(axis=1)` |
| [Divide each row](#numpy) | `x / x.sum(axis=1, keepdims=True)` |
| [Every pair](#np-shapes) | `a[:, None] - b`, or `a @ b.T` |
| [Split into heads](#np-shapes) | `x.reshape(T, H, -1).transpose(1, 0, 2)` |
| [One number per row](#np-loops) | `x[np.arange(n), idx]` |
| [Sum by group](#np-loops) | `np.add.at(sums, labels, x)` |
| [k best](#numpy) | `np.argpartition(-s, k)[:k]`, then sort those |
| [Cosine similarity](#numpy) | length 1 first, then `@` |

## Every trick
@@TRICKS NumPy@@

## Before you say "done"
1. Did you say the shape of every line?
2. `keepdims=True` where you divide?
3. Is a large array built in the middle?
4. Did you test with a batch of one, and with different sizes for each axis?
