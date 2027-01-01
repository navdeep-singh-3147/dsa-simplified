title: Functions, arguments and closures
lead: A function is a value, like a number or a list. You can store it, pass it on, and return it. Decorators are built only from this.
---
## Arguments: all the forms
```python run Every kind in one function
def train(data, lr=0.1, *extra, epochs=1, **other):
    print(data, lr, extra, epochs, other)

train("x")
train("x", 0.5, "a", "b", epochs=3, seed=7)
```

| You write | It means |
|---|---|
| `lr=0.1` | A default value |
| `*extra` | All other arguments by position, in a tuple |
| `epochs` after the star | It can only be given by name |
| `**other` | All other arguments by name, in a dict |

In a **call**, the stars do the opposite: they unpack.

```python run Unpack a list and a dict
def add(a, b, c):
    return a + b + c
print(add(*[1, 2, 3]), add(**{"a": 1, "b": 2, "c": 3}))
```

@trick Pass everything on
`def wrapper(*args, **kwargs): return f(*args, **kwargs)` takes any arguments and gives them to `f` unchanged. This line is in every [decorator](#pa-deco).
@end

`def f(a, /, b, *, c)`: everything before `/` only by position, everything after `*` only by name. You see it in library code.

## Where does Python look for a name?
In four places, in this order. The short form is **LEGB**:

@steps
1. **Local:** inside the function.
2. **Enclosing:** in the function around it.
3. **Global:** in the file.
4. **Built-in:** names such as `len`.
@end

One rule surprises people: if a function **assigns** to a name anywhere, this name is local in the **whole** function.

```python run The error that nobody expects
n = 5
def show():
    print(n)        # n is local here, because of the next line, and has no value yet
    n = 6
try:
    show()
except UnboundLocalError as e:
    print("UnboundLocalError")
```

`global n` uses the name of the file, `nonlocal n` the name of the function around it.

## Closures: a function with a backpack
A function that is made inside another one takes the outer variables with it, like in a backpack. The outer function can be finished long ago.

```python run A counter without a class
def counter():
    n = 0                       # goes into the backpack
    def step():
        nonlocal n              # change the one in the backpack, do not make a new one
        n += 1
        return n
    return step                 # the function, without ()

a, b = counter(), counter()
print(a(), a(), b())            # each has its own backpack
print(a.__closure__[0].cell_contents)
```

### The trap with loops
The backpack holds the **variable**, not its value at that moment.

```python run Before and after
fs = [lambda: i for i in range(3)]          # all three look at the same i, later
ok = [lambda i=i: i for i in range(3)]      # the default stores the value now
print([f() for f in fs], [f() for f in ok])
```

@trick i=i stores the value now
The same trap appears with buttons, threads and callbacks that are made in a loop. Say why: "a default value is computed when the function is made." So the trap of the last page is the cure here.
@end

## Worked example
@ladder pipeline

@dry pipeline

`functools.partial` is a ready-made closure. It fixes some arguments of a function:

```python run partial
from functools import partial
to_binary = partial(int, base=2)
print(to_binary("101"), to_binary("11"))
```

@say "Closure or class?"
"Both can remember something between calls. I take a closure for one function with a little state, and a class when there are several methods or when somebody wants to look at the state."
@end

## Common mistakes
- **`return step()` in place of `return step`.** With brackets, you return the result.
- **Forgetting `nonlocal`.** You get an `UnboundLocalError`.
- **Too many positional arguments.** Put a `*` before the settings, so that `f(data, True, False)` is not possible.
- **Using a name such as `list`, `id` or `sum`** for your own variable. Then the built-in one is hidden.

## Practise
{{pipeline}} {{memoize}}
