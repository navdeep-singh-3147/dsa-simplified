title: All core Python tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Code in one line each
| Job | The line |
|---|---|
| [Safe default list](#py-names) | `out = [] if out is None else out` |
| [Copy](#py-names) | `a[:]` for one level, `copy.deepcopy(a)` for all |
| [Pass on all arguments](#py-func) | `f(*args, **kwargs)` |
| [Store the loop value](#py-func) | `lambda i=i: i` |
| [Sort down, then up](#py-lambda) | `key=lambda r: (-r[1], r[0])` |
| [Key with the largest value](#py-lambda) | `max(d, key=d.get)` |
| [Turn a table](#py-lambda) | `zip(*rows)` |
| [Remove duplicates, keep the order](#py-comp) | `list(dict.fromkeys(xs))` |
| [Group](#py-comp) | `groups = defaultdict(list)` |
| [Join two dicts](#py-comp) | `a \| b` |
| [Second way to build an object](#py-class) | `@classmethod def from_x(cls, ...)` |
| [Keep the first error](#py-errors) | `raise MyError(...) from e` |

## Every trick
@@TRICKS Core Python@@

## Questions with a short answer
| Question | Answer |
|---|---|
| `is` or `==`? | Same object, or same value |
| List or tuple? | A tuple cannot change, so it can be a key |
| `sort` or `sorted`? | Changes the list and returns `None`, or returns a new list |
| `*args`, `**kwargs`? | The other arguments, as a tuple and as a dict |
| `@classmethod` or `@staticmethod`? | Gets the class, or gets nothing |
| Shallow or deep copy? | Inner objects are shared, or copied too |
| `__str__` or `__repr__`? | For users, or for developers. Write `__repr__` first |
