title: Classes and special methods
lead: Practical rounds often ask for a small class. Here is everything you need, from __init__ to @property.
---
## The idea
A class is a plan for a house, an object is a house. All houses share the plan (the methods), but each has its own furniture (the values in `self`).

```python run A small class
class Account:
    bank = "City Bank"                       # belongs to the class: one for all

    def __init__(self, owner, money=0):
        self.owner, self.money = owner, money       # belongs to this object

    def pay_in(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.money += amount
        return self                          # so that calls can be joined

a = Account("Ann").pay_in(50).pay_in(20)
print(a.owner, a.money, a.bank)
print(Account.pay_in(a, 1).money)            # a.pay_in(1) is short for this
```

## Special methods: speak Python's language
Python calls them for you. Their names have two underscores on each side, so people call them "dunder" methods.

| You write | Python calls |
|---|---|
| `print(x)`, `repr(x)` | `__str__`, otherwise `__repr__` |
| `x == y`, `x < y` | `__eq__`, `__lt__` |
| `x in {...}` or as a key | `__hash__`, then `__eq__` |
| `x + y`, `2 * x` | `__add__`, `__rmul__` |
| `len(x)`, `if x:` | `__len__`, or `__bool__` first |
| `x[i]`, `x[i] = v` | `__getitem__`, `__setitem__` |
| `for a in x` | `__iter__` |
| `x(3)` | `__call__` |
| `with x:` | `__enter__`, `__exit__` |

@ladder vector_class

@dry vector_class

@trick __eq__ and __hash__ belong together
Equal objects must have equal hashes. If you write only `__eq__`, Python sets the hash to `None`, and your objects can no longer be in a set.
@end

@trick __lt__ is enough to sort
`sorted`, `min` and `heapq` only use `<`. So one method, `__lt__`, makes your objects sortable. For all comparisons, use `functools.total_ordering`.
@end

## Three kinds of methods
| | First argument | Use it for |
|---|---|---|
| Normal method | `self`: the object | Everything that uses its values |
| `@classmethod` | `cls`: the class | Another way to **make** an object |
| `@staticmethod` | nothing | A helper that only belongs here by topic |

```python run All three, and a property
class Model:
    def __init__(self, layers):
        self.layers = layers

    @classmethod
    def from_text(cls, text):                # a second way to build one
        return cls([int(x) for x in text.split("-")])

    @staticmethod
    def weights(a, b):
        return a * b + b

    @property
    def size(self):                          # looks like a value, runs like a method
        return sum(self.weights(a, b) for a, b in zip(self.layers, self.layers[1:]))

m = Model.from_text("4-8-2")
print(m.layers, m.size)                      # m.size without ()
```

**Why `cls` and not `Model`?** A subclass that calls `from_text` then gets an object of the **subclass**.

## dataclass: less typing
```python run Write only the fields
from dataclasses import dataclass, field

@dataclass(order=True)
class Job:
    priority: int
    name: str = field(compare=False)
    tags: list = field(default_factory=list, compare=False)     # a new list for each object

a, b = Job(2, "train"), Job(1, "test", ["fast"])
print(a)
print(a == Job(2, "other"), min(a, b).name)
```

It writes `__init__`, `__repr__` and `__eq__` for you. `frozen=True` makes the objects unchangeable, so they can be keys. `slots=True` saves memory. A plain `tags: list = []` is refused with an error, because it would be the shared-list trap.

## Inheritance
```python run super and the order of the search
class Base:
    def __init__(self, name):
        self.name = name
    def run(self):
        return f"{self.name}: load > {self.step()} > save"      # calls the method of the subclass
    def step(self):
        raise NotImplementedError

class Clean(Base):
    def __init__(self, name, limit):
        super().__init__(name)               # first the part of the parent
        self.limit = limit
    def step(self):
        return f"cut at {self.limit}"

print(Clean("texts", 100).run())

class A:
    def hi(self): return "A"
class B(A):
    def hi(self): return "B" + super().hi()
class C(A):
    def hi(self): return "C" + super().hi()
class D(B, C):
    pass
print(D().hi(), [k.__name__ for k in D.__mro__])
```

`__mro__` is the order in which Python searches. `super()` means "the next one in this order", and that is not always the parent: in `B`, it calls `C`.

An **abstract** class cannot be used directly. It says what every subclass must have:

```python run The error comes early
from abc import ABC, abstractmethod

class Retriever(ABC):
    @abstractmethod
    def search(self, query): ...

class Broken(Retriever):
    pass
try:
    Broken()
except TypeError as e:
    print("TypeError: search is missing")
```

@say "Inheritance or composition?"
"I use inheritance only if the new class really **is** a kind of the old one. Otherwise I give the object its parts as arguments: `Search(retriever, ranker)`. Then I can change one part, and use a fake one in a test."
@end

## Memory: `__slots__`
Each normal object has its own dict for its values. With `__slots__ = ("x", "y")`, it has fixed places. That saves much memory with millions of objects, and a typing mistake such as `p.z = 1` raises an error.

## Common mistakes
- **A list in the class body.** All objects share it.
- **Forgetting `super().__init__()`.** In PyTorch, this gives an error at the first layer.
- **`__str__` but no `__repr__`.** In a list, you then see `<Job object at 0x...>`. Write `__repr__` first.
- **Getters and setters for everything.** Use a plain value, and change it to a `@property` only when you need a check.

## Practise
{{vector_class}} {{lru_cache}} {{peekable}}
