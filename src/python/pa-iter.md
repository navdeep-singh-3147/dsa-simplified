title: Iterators
lead: Everything that works in a for loop follows one small rule with two methods. Know the rule, and you can make your own objects work there too.
---
## The idea
A book and a bookmark. The **book** can be read many times, by many people. Each reader uses an own **bookmark**, which only moves forward.

- The book is an **iterable**: a list, a text, a dict, a file.
- The bookmark is an **iterator**. It knows one thing: "what comes next?"

## What a for loop really does
```python run for, written by hand
it = iter(["a", "b"])          # ask the book for a bookmark:  calls __iter__
while True:
    try:
        x = next(it)           # the next page:                calls __next__
    except StopIteration:      # the book is over
        break
    print(x, end=" ")
```

| | Iterable | Iterator |
|---|---|---|
| Method | `__iter__` | `__next__`, and `__iter__` that returns itself |
| Examples | `list`, `str`, `dict`, `range` | `map`, `zip`, an open file, a generator |
| How often? | As often as you like | Once |
| `len(x)` | Mostly | No |

```python run Who is what?
a = [1, 2]
it = iter(a)
print(iter(a) is a, iter(it) is it)         # a list gives a new iterator, an iterator gives itself
print(next(it), list(it), list(it))         # the rest, then nothing
print(next(it, "empty"))                    # a default, in place of StopIteration
```

@trick Is it an iterator? Ask iter(x) is x
If it is true, you can go through it only once. So never loop twice over an argument before you know this. If you must, write `items = list(items)` first.
@end

## Write your own
```python run Book and bookmark in two classes
class Countdown:                            # the book
    def __init__(self, n):
        self.n = n
    def __iter__(self):
        return CountdownIterator(self.n)    # a new bookmark for each loop

class CountdownIterator:                    # the bookmark
    def __init__(self, n):
        self.n = n
    def __iter__(self):
        return self
    def __next__(self):
        if self.n == 0:
            raise StopIteration
        self.n -= 1
        return self.n + 1

c = Countdown(3)
print(list(c), list(c))                     # works twice
```

The second class is only needed to understand it. In real code, `__iter__` is a [generator](#pa-gen), and that is two lines:

```python run The short way
class Countdown:
    def __init__(self, n):
        self.n = n
    def __iter__(self):
        yield from range(self.n, 0, -1)

c = Countdown(3)
print(list(c), list(c), max(c), 2 in c)     # max, in and sum work too
```

## Worked example
@ladder peekable

@dry peekable

@trick An object of your own as a mark
`EMPTY = object()` and `x is EMPTY`. Use it when `None` can be a real value: in caches, for default arguments, and as the end mark of a queue.
@end

## Two forms of `iter` that few people know
`iter(f, stop)` calls `f()` again and again, until it returns `stop`.

```python run Read until the empty text
import io
file = io.StringIO("abcdefg")
print(list(iter(lambda: file.read(3), "")))
```

And the same iterator twice in `zip` makes pairs:

```python run zip with one iterator
it = iter([1, 2, 3, 4, 5, 6])
print(list(zip(it, it)))                    # takes from the same bookmark twice
```

@say "What is the difference between an iterable and an iterator?"
"An iterable can give me an iterator. The iterator holds the place and gives the next item. A list is iterable, but it is not an iterator, so I can loop over it as often as I want."
@end

## Common mistakes
- **`return self` in the class with the data.** Then a second loop, or two loops inside each other, disturb each other.
- **Forgetting `StopIteration`.** The loop never ends.
- **Testing `if it:`** for an iterator. It is always true, also when it is empty.
- **`zip` with different lengths** loses the rest without a warning. Use `strict=True`.

## Practise
{{peekable}} {{flat_items}}
