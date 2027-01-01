title: Context managers
lead: with makes sure that something is closed, released or restored, whatever happens in between.
---
## The idea
A hotel room: you check in, you use it, you check out. The check-out must happen also if there was a problem during the stay. `with` is the front desk that never forgets it.

```python run Without and with
import io

f = io.StringIO("data")          # like an open file
try:
    text = f.read()
finally:
    f.close()                    # you must remember this every time

with io.StringIO("data") as f:   # the same, and nobody can forget it
    text = f.read()
print(text, f.closed)
```

## How it works
```python run The two methods
class Room:
    def __enter__(self):
        print("check in")
        return "room 7"                  # this is what `as` gets

    def __exit__(self, kind, error, trace):
        print("check out, error:", kind.__name__ if kind else None)
        return False                     # False: the error goes on. True: it is swallowed

with Room() as r:
    print("sleep in", r)

try:
    with Room():
        1 / 0
except ZeroDivisionError:
    print("the error still came out")
```

@steps
1. `with` calls `__enter__`. Its result goes to the name after `as`.
2. The block runs.
3. `__exit__` runs in **every** case: at the normal end, after an error, and after `return` or `break`.
4. If there was an error and `__exit__` returns something true, the error is swallowed.
@end

## The short form with yield
```python run A timer
from contextlib import contextmanager
import time

@contextmanager
def timer(name, log):
    start = time.perf_counter()          # before the block
    try:
        yield                            # the block runs here
    finally:                             # after the block, in every case
        log[name] = time.perf_counter() - start

log = {}
with timer("sum", log):
    sum(range(10000))
print(list(log), log["sum"] > 0)
```

@trick try, yield, finally
These three lines are the whole pattern. Without `try` and `finally`, an error in the block jumps over your clean-up. This is the point that interviewers check.
@end

## Worked example
@ladder override

@dry override

## Where you meet them
| Code | What it makes sure |
|---|---|
| `with open(path) as f` | The file is closed |
| `with lock:` | The lock is given back. See [threads](#pa-conc) |
| `with torch.no_grad():` | Gradients are on again afterwards |
| `with db.begin():` | Saved if all is fine, undone after an error |
| `with ThreadPoolExecutor() as pool:` | All jobs are finished |
| `with pytest.raises(ValueError):` | The error **must** come |
| `with suppress(FileNotFoundError):` | This one error is ignored |

Several at once: `with open(a) as x, open(b, "w") as y:`. For async code, there is `async with`, with `__aenter__` and `__aexit__`.

```python run A transaction
from contextlib import contextmanager

@contextmanager
def transaction(rows):
    copy = list(rows)
    try:
        yield rows
    except Exception:
        rows[:] = copy                   # undo everything
        raise                            # and do not hide the error

rows = [1, 2]
try:
    with transaction(rows) as r:
        r.append(3)
        raise RuntimeError
except RuntimeError:
    pass
print(rows)
```

@say "Class or contextmanager?"
"For one simple start and end, I use `@contextmanager`. I write a class if the object has more methods, or if it must be used several times."
@end

## Common mistakes
- **No `try` and `finally` around `yield`.**
- **`return True` in `__exit__`** without thinking. All errors disappear.
- **Two `yield`** in one context manager. Exactly one is allowed.
- **Using the file after the block.** It is closed.

## Practise
{{override}} {{retry_on}}
