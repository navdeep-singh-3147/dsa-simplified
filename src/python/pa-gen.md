title: Generators
lead: A function that can stop in the middle, give out a value, and go on later. It is the easiest way to work with data that does not fit into memory.
---
## The idea
A baker can bake 1,000 rolls in the morning and store them. Or she bakes one roll when a customer asks. The second way needs no storage, and if only ten customers come, she bakes only ten.

`return` is the first baker, `yield` is the second.

```python run Watch when the code runs
def bake(n):
    for i in range(1, n + 1):
        print(f"(bake {i})", end=" ")
        yield i

rolls = bake(1000)                 # nothing is baked yet
print("open", end=" ")
print(next(rolls), next(rolls))    # only two are baked
```

@steps
1. Calling the function runs **nothing**. You only get a generator.
2. `next` runs the code to the first `yield`, gives out the value, and **freezes** the function with all its variables.
3. The next `next` goes on right after the `yield`.
4. At the end of the function, `StopIteration` comes by itself.
@end

## How much memory does it save?
```python run One million squares
import sys
as_list = [x * x for x in range(1_000_000)]
as_generator = (x * x for x in range(1_000_000))
print(sys.getsizeof(as_list) // 1_000_000, "MB for the list alone,", sys.getsizeof(as_generator) < 300)
print(sum(as_list) == sum(as_generator))
```

The list needs about 8 MB for the addresses, and the numbers come on top. The generator needs less than 300 bytes, no matter how many numbers there are.

## Worked example 1: windows
@ladder sliding_windows

@dry sliding_windows

@trick deque(maxlen=n) is a window that cleans itself
A new item comes in on the right, and the oldest one falls out on the left. With a list, you would need `pop(0)`, which moves all the others.
@end

## A pipeline of generators
This is the use that interviewers want to hear: clean a large file in several steps, with one line in memory at a time.

```python run Each step asks the one before
def read(lines):
    for line in lines:                       # an open file works the same way
        yield line.strip()

def parse(rows):
    for row in rows:
        name, _, score = row.partition(",")
        if score:                            # leave out broken lines
            yield name, float(score)

def batches(items, size):
    part = []
    for x in items:
        part.append(x)
        if len(part) == size:
            yield part
            part = []
    if part:                                 # do not forget the rest
        yield part

raw = ["ann,0.9\n", "broken\n", "bob,0.4\n", "cat,0.7\n"]
for b in batches(parse(read(raw)), 2):
    print(b)
```

Nothing runs until the last loop asks for a batch. Then the request goes back through all steps, and one line comes forward.

## yield from, and a generator that listens
`yield from x` gives out all items of `x`. It is the short form of `for i in x: yield i`.

@ladder flat_items

@dry flat_items

A generator can also **receive** values with `send`. You rarely write this, but it is the root of `async`:

```python run A running average
def average():
    total, n, mean = 0, 0, None
    while True:
        x = yield mean                       # give out the mean, then wait for a number
        total, n = total + x, n + 1
        mean = total / n

a = average()
next(a)                                      # run to the first yield
print(a.send(10), a.send(20), a.send(60))
```

@say "When would you not use a generator?"
"When I need the data twice, when I need its length or an index, or when it is small and a list is simpler. A generator is also harder to debug, because the error comes later, when somebody uses it."
@end

## Common mistakes
- **Using it twice.** The second time it is empty, without an error.
- **`return [..]` in a generator.** The list is not given out, it is lost inside `StopIteration`.
- **A file that is already closed:** `with open(p) as f: return (l for l in f)`. The block is over before the first line is read. Put the `yield` **inside** the `with`.
- **Checking the arguments inside.** The check runs only at the first `next`. Check in a normal function that returns the generator.

## Practise
{{sliding_windows}} {{flat_items}} {{stop_stream}}
