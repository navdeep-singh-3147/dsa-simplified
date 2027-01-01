title: Errors, types and tests
lead: These three separate a script from code that a team can use. In a practical round, they often decide the result.
---
## try, except, else, finally
```python run What runs when?
def load(text):
    try:
        x = int(text)              # only the line that can fail
    except ValueError:
        print("no number", end=", ")
        return None
    else:
        print("fine", end=", ")    # only if there was no error
        return x
    finally:
        print("done")              # always, even after return

load("5")
load("x")
```

@trick Catch little, and catch it late
Put only the line that can fail into `try`, and name the error. Catch it where you can **do** something about it. If you cannot, let it go up.
@end

## Your own errors
```python run A cause that is not lost
class ConfigError(Exception):
    """The settings are wrong."""

def read_port(config):
    try:
        return int(config["port"])
    except (KeyError, ValueError) as e:
        raise ConfigError("port is missing or not a number") from e     # keeps the first error

try:
    read_port({"port": "abc"})
except ConfigError as e:
    print(type(e).__name__, "|", e, "|", type(e.__cause__).__name__)
```

Good habit: one base class for all errors of your package. Then the caller can catch all of them with one line.

### Ask first, or try first?
Python people like **try first**: `try: return d[k]`, in place of `if k in d`. With files and networks it is also safer: the file can disappear between your check and your use.

## Type hints
They do **not** change how the code runs. They help the reader, the editor, and a checker such as `mypy`.

```python run The forms you need
from typing import Callable, Iterable, Protocol

def top(scores: dict[str, float], k: int = 3) -> list[tuple[str, float]]:
    return sorted(scores.items(), key=lambda p: -p[1])[:k]

def find(names: Iterable[str], test: Callable[[str], bool]) -> str | None:
    return next((n for n in names if test(n)), None)

class Embedder(Protocol):                       # anything that has this method fits
    def embed(self, text: str) -> list[float]: ...

print(top({"a": 0.2, "b": 0.9}, 1), find(["x", "yy"], lambda n: len(n) > 1))
print(top.__annotations__["k"])
```

@trick Take the general, return the exact
Accept `Iterable` or `Sequence`, so that lists, tuples and generators fit. Return `list` or `dict`, so that the caller knows what to expect.
@end

Python does not check the types while running. For data from outside, such as the answer of a model, use Pydantic or [check it yourself](#pt-agent).

## Tests
In an interview, three `assert` lines are enough. In a project, use `pytest`:

```python test_top.py
import pytest

@pytest.mark.parametrize("scores, k, want", [
    ({"a": 1, "b": 2}, 1, [("b", 2)]),      # the normal case
    ({}, 3, []),                            # empty
    ({"a": 1}, 9, [("a", 1)]),              # k is too large
])
def test_top(scores, k, want):
    assert top(scores, k) == want

def test_bad_port():
    with pytest.raises(ConfigError):
        read_port({})
```

```python run The same in an interview
def top(scores, k):
    return sorted(scores.items(), key=lambda p: -p[1])[:k]

for scores, k, want in [({"a": 1, "b": 2}, 1, [("b", 2)]), ({}, 3, []), ({"a": 1}, 9, [("a", 1)])]:
    got = top(scores, k)
    assert got == want, f"{scores}, {k}: got {got}, want {want}"
print("all fine")
```

**How do you test code that calls a model or the clock?** Give them as arguments: `ask(prompt, model)`, `retry(f, sleep=time.sleep)`. In the test you pass a fake. This is called dependency injection, and it is easier than patching.

@say When they ask "how would you make this ready for production?"
"Check the input at the border, raise clear errors, add type hints, write tests for the normal case and the edges, log what happens, and give every call to the outside a time limit."
@end

## Common mistakes
- **`except:` or `except Exception: pass`.** Your own mistakes disappear.
- **`return` in `finally`.** It swallows the error.
- **`raise e` in place of `raise`.** It adds noise to the traceback.
- **`assert` for checking user input.** With `python -O`, all asserts are removed.

## Practise
{{parse_tool_call}} {{retry}} {{fix_python}}
