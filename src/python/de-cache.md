title: Caches, LRU and LFU
lead: A cache keeps what you will probably need again. When it is full, one item must go. The rule for who goes is the whole question.
---
## The idea
Your desk has space for five books. You need a sixth one. Which one do you put back on the shelf? Probably the one that you have not touched for the longest time. This rule is called **LRU**: least recently used.

| Rule | Who leaves | Good when | Weak point |
|---|---|---|---|
| LRU | Not used for the longest time | What was used lately is used again | One walk through everything pushes out the useful items |
| LFU | The fewest uses | A few items are always popular | Old stars stay for ever |
| FIFO | The oldest | Very simple | Ignores the use |
| TTL | Older than a time limit | Data becomes wrong with time | Needs a clock |

## Worked example 1: LRU
@ladder lru_cache

@dry lru_cache

@trick Two dummy nodes
With an empty node at each end, every real node always has a neighbour on both sides. So taking out and putting in need no `if`.
@end

@trick The node knows its key
When the oldest node leaves, you must remove it from the dict too. So the node stores the key, and not only the value. Forgetting this is the classic mistake.
@end

@say The best order in the interview
"I need to find a key in O(1), so a dict. I need the order of use and must move items in O(1), so a doubly linked list. In Python, `OrderedDict` has both. I write it with that first, and then by hand if you like."
@end

## Worked example 2: LFU
@ladder lfu_cache

@dry lfu_cache

## Go deeper
### For functions: @lru_cache
```python run The library version, and how to see whether it helps
from functools import lru_cache

@lru_cache(maxsize=2)
def slow(x):
    print("compute", x)
    return x * x

for x in [1, 2, 1, 3, 2]:
    slow(x)
print(slow.cache_info())
```

`hits` and `misses` tell you whether the cache is useful. In an interview, always name this number: the **hit rate**.

### With a time limit
```python run A cache in which entries become too old
from collections import OrderedDict

class TTLCache:
    """Entries live for `seconds`. All have the same limit, so the oldest is always first."""
    def __init__(self, seconds):
        self.seconds, self.data = seconds, OrderedDict()      # key -> (value, time)

    def _clean(self, now):
        while self.data and next(iter(self.data.values()))[1] <= now - self.seconds:
            self.data.popitem(last=False)

    def put(self, key, value, now):
        self._clean(now)
        self.data[key] = (value, now)
        self.data.move_to_end(key)

    def get(self, key, now):
        self._clean(now)
        return self.data.get(key, (None,))[0]

c = TTLCache(10)
c.put("weather", "sunny", now=0)
print(c.get("weather", now=9), c.get("weather", now=10))
```

@trick Pass the time in
`now` is an argument and not `time.time()` inside the class. So you can test it without waiting. Say this, because it shows experience.
@end

## Common mistakes
- **`get` does not count as a use.**
- **`put` on an existing key** adds a second node in place of changing the old one.
- **Removing before adding** when the key already exists. Then an item leaves for no reason.
- **`list.remove` for the order.** That is O(n).

## Practise
{{lru_cache}} {{lfu_cache}}
