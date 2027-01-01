title: All advanced Python tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Code in one line each
| Job | The line |
|---|---|
| [Is it used up after one loop?](#pa-iter) | `iter(x) is x` |
| [Next item, or a default](#pa-iter) | `next(it, END)` |
| [Window over a stream](#pa-gen) | `deque(maxlen=n)` and `yield tuple(last)` |
| [Pass on all items](#pa-gen) | `yield from other` |
| [Parts of a stream](#pa-itools) | `while part := list(islice(it, n))` |
| [All neighbours](#pa-itools) | `pairwise(xs)`, or `zip(a, a[1:])` |
| [Decorator](#pa-deco) | `wraps(f)`, `*args, **kwargs`, `return` |
| [Decorator with settings](#pa-deco) | Settings, function, arguments |
| [Context manager](#pa-ctx) | `try: yield`, `finally: ...` |
| [Many API calls](#pa-conc) | `Semaphore(n)` and `gather` |
| [Old library in async code](#pa-conc) | `await asyncio.to_thread(f)` |
| [Cache](#pa-itools) | `@lru_cache(maxsize=1000)` |

## Every trick
@@TRICKS Advanced Python@@

## Questions with a short answer
| Question | Answer |
|---|---|
| Iterable or iterator? | Can give an iterator, or holds the place itself |
| Generator or iterator? | Every generator is an iterator, written with `yield` |
| `yield` or `return`? | Gives a value and waits, or ends the function |
| What is the GIL? | Only one thread runs Python code at a time |
| Threads or processes? | For waiting, or for computing |
| What is a coroutine? | A function that can wait without blocking the others |
| How is memory freed? | By counting references, plus a collector for circles |
