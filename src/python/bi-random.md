title: Random numbers in code
lead: Draw a fair sample, shuffle fairly, simulate. For ML roles, this page is worth more than most hard problems.
---
## Why interviewers like it
It mixes coding and probability, and it is real work: sampling training data, shuffling batches, splitting data, A/B tests. Often the code is five lines, and the real question is: **"Why is it fair?"**

## Worked example 1: a sample from a stream
@ladder reservoir

@dry reservoir

@trick The last item tells you the chance
Ask: "If the stream ended **now**, would it be fair?" Item number n must then be in the sample with the chance k / n. So this is its chance to come in, and nothing else has to be known.
@end

### Why does it stay fair?
For k = 1 and n = 4 items, the second item is chosen with 1/2. Then it must survive item 3 (chance 2/3) and item 4 (chance 3/4):

1/2 · 2/3 · 3/4 = 1/4. Each factor cancels with the next one.

## Worked example 2: a fair shuffle
@ladder shuffle

@dry shuffle

```python run The wrong shuffle, measured
import random
from collections import Counter

def wrong(a):
    for i in range(len(a)):
        j = random.randint(0, len(a) - 1)        # the whole list
        a[i], a[j] = a[j], a[i]
    return tuple(a)

random.seed(0)
count = Counter(wrong([1, 2, 3]) for _ in range(60000))
print({k: f"{100 * v / 60000:.0f}%" for k, v in sorted(count.items())})     # fair would be 17% each
```

@trick Test chance with counting
Run it 60,000 times with a small input and count. An unfair version is visible at once. Say this in the interview: it is how you test random code.
@end

## Worked example 3: throw away and try again
@ladder rand10

@dry rand10

### Uniform points in a circle
The same trick: draw a point in the square, and reject it if it is outside. If you draw angle and radius directly, the radius must be `sqrt(random())`. Otherwise too many points are near the centre.

```python run How many points are in the inner half?
import math, random
random.seed(0)

def share(radius):
    return round(sum(radius() < 0.5 for _ in range(50000)) / 50000, 2)

print("wrong:", share(random.random), "  right:", share(lambda: math.sqrt(random.random())))
# the inner circle with radius 0.5 has a quarter of the area
```

## Draw with weights
Add up the weights, throw a number, and find its place with binary search: [random pick with weight](#bisect). Language models choose the next token like this, see [generation](#lm-generate).

## From one distribution to another
If you can draw a uniform number u between 0 and 1, you can draw from others. Put u into the **inverse** of the cumulative distribution.

```python run Waiting times and a normal distribution
import math, random
random.seed(0)

def exponential(rate):
    return -math.log(1 - random.random()) / rate

def normal():                            # Box-Muller: two uniform numbers give a normal one
    u, v = 1 - random.random(), random.random()
    return math.sqrt(-2 * math.log(u)) * math.cos(2 * math.pi * v)

xs = [exponential(0.5) for _ in range(100000)]
ys = [normal() for _ in range(100000)]
print("mean waiting time", round(sum(xs) / len(xs), 1))
print("normal: mean", abs(round(sum(ys) / len(ys), 1)), "variance", round(sum(y * y for y in ys) / len(ys), 1))
```

## Simulate in place of computing
If a probability is hard to compute, play the game many times. This is the **Monte Carlo** method. The error falls with 1 / √n: for one more digit, you need 100 times more rounds.

```python run How often do two of 23 people share a birthday?
import random
random.seed(0)
rounds = 20000
hits = sum(len({random.randrange(365) for _ in range(23)}) < 23 for _ in range(rounds))
print(round(hits / rounds, 2))
```

## Split data so that it stays the same tomorrow
`random.random() < 0.8` gives another split in each run, and new data moves old rows. Take a **hash** of the id in place of a random number. Then the same user is always on the same side.

```python run A split that never changes
import hashlib

def side(user_id, test_share=0.2, name="exp-1"):
    h = int(hashlib.md5(f"{name}:{user_id}".encode()).hexdigest(), 16)
    return "test" if h % 1000 < 1000 * test_share else "train"

users = range(10000)
print(side(42), side(42), round(sum(side(u) == "test" for u in users) / 10000, 2))
```

A/B tests give users to the variants in exactly this way. The name of the experiment is part of the key, so that two experiments do not get the same groups. Do not use Python's own `hash()` for texts: it changes with every start of the program.

@say "How do you test a random function?"
"I fix the seed, so that the test always gives the same result. I check what must always hold: the length, no item lost. And I run it many times with a small input and compare the shares with the expected ones."
@end

## Common mistakes
- **A new seed inside a loop.** Then every round gives the same numbers.
- **No seed at all** in an experiment. You cannot repeat it.
- **`random.randint(0, n)`** includes n. `randrange(n)` does not.
- **The same seed for every worker.** All of them then load the same "random" data.

## Practise
{{reservoir}} {{shuffle}} {{rand10}} {{weighted_pick}} {{random_set}}
