title: Decorators
lead: Put something around a function without changing it: a cache, a timer, a retry. "Write a decorator" is a classic Python task in interviews.
---
## The idea
You have a present. You do not change the present, you put paper around it. Whoever opens it gets the same present, but first sees the paper.

A decorator takes a function and returns a **new** function around it. `@` is only a short form:

```python run With and without @
def loud(f):
    def wrapper(*args, **kwargs):          # the paper: takes any arguments
        return f(*args, **kwargs).upper()  # the present, with a change afterwards
    return wrapper

def hi(name):
    return f"hi {name}"
hi = loud(hi)                              # this line ...

@loud                                      # ... is the same as this one
def bye(name):
    return f"bye {name}"

print(hi("ann"), "|", bye("bob"))
```

You need two things from before: a function is a value, and the inner function remembers `f`. That is a [closure](#py-func).

## The pattern to learn by heart
```python The five parts
import functools

def decorator(f):
    @functools.wraps(f)                    # 1. keep the name and the description
    def wrapper(*args, **kwargs):          # 2. take any arguments
        ...                                # 3. before the call
        result = f(*args, **kwargs)        # 4. call it, and keep the result
        ...                                # 5. after the call
        return result                      #    never forget the return
    return wrapper                         #    the function, without ()
```

```python run A timer and a counter
import functools, time

def timed(f):
    @functools.wraps(f)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return f(*args, **kwargs)
        finally:                                     # also after an error
            wrapper.seconds += time.perf_counter() - start
            wrapper.calls += 1
    wrapper.seconds, wrapper.calls = 0.0, 0          # a function can carry values
    return wrapper

@timed
def work(n):
    """Add up n numbers."""
    return sum(range(n))

work(1000), work(2000)
print(work.__name__, "|", work.__doc__, "|", work.calls, "calls |", work.seconds > 0)
```

@trick Three words: wraps, args, return
Most broken decorators miss one of them: `wraps(f)`, `*args, **kwargs`, or the `return` in the wrapper. Check them aloud before you say "done".
@end

## Worked example 1: a cache
@ladder memoize

@dry memoize

## Worked example 2: a decorator with arguments
`@retry_on(TimeoutError, tries=3)` is a call. It must return a decorator. So there are three functions inside each other.

```text Who gets what?
retry_on(error, tries)       the settings       returns decorate
    decorate(f)              the function       returns wrapper
        wrapper(*args)       each call          returns the result
```

@ladder retry_on

@dry retry_on

@trick Settings, function, arguments
Say these three words while you write the three `def` lines. Then the order is always right.
@end

## Several decorators
The one next to the function is applied first. So it is the **inner** one.

```python run The order matters
def box(mark):
    def decorate(f):
        return lambda *a: mark + f(*a) + mark
    return decorate

@box("*")
@box("-")
def word():
    return "x"
print(word())            # box("*")(box("-")(word))
```

A real case: with `@retry` outside and `@timed` inside, you measure each try. The other way around, you measure all tries together.

## Decorators on classes, and a registry
A decorator can also get a class, or only **note** something and return the function unchanged. Many frameworks find your tools and routes like this:

```python run Collect functions by name
TOOLS = {}

def tool(f):
    TOOLS[f.__name__] = f
    return f                     # unchanged

@tool
def add(a, b):
    return a + b

@tool
def upper(text):
    return text.upper()

print(sorted(TOOLS), TOOLS["add"](2, 3))
```

## Decorators you meet every day
| Decorator | Does |
|---|---|
| `@property` | A method that looks like a value |
| `@classmethod`, `@staticmethod` | [Other kinds of methods](#py-class) |
| `@dataclass` | Writes `__init__`, `__repr__` and `__eq__` |
| `@functools.lru_cache` | Stores results |
| `@contextmanager` | Makes a [context manager](#pa-ctx) from a generator |
| `@torch.no_grad()` | No gradients inside this function |
| `@app.get("/")` | FastAPI: call this function for this address |

@say "Where did you use one?"
Have one true example ready. Good ones: a retry around a model API, a log line with time and tokens for each call, a check of the user's rights, a cache for embeddings.
@end

## Async functions
A normal wrapper around an `async` function only gets a coroutine, not the result. The wrapper must be async too:

```python run The async form
import asyncio, functools

def logged(f):
    @functools.wraps(f)
    async def wrapper(*args, **kwargs):
        result = await f(*args, **kwargs)
        print("got", result)
        return result
    return wrapper

@logged
async def ask(q):
    await asyncio.sleep(0)
    return q.upper()

asyncio.run(ask("hi"))
```

## Common mistakes
- **No `return`** in the wrapper. Every function gives `None`.
- **`return wrapper()`** with brackets. It runs at once, when the file is loaded.
- **Work in the outer function.** It runs once when the file is loaded, not at each call.
- **`@retry_on` without brackets,** if it expects settings.

## Practise
{{memoize}} {{retry_on}} {{pipeline}}
