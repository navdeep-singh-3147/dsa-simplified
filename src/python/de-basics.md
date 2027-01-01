title: How to design a data structure
lead: The question gives you methods and their speed. You choose what to store. Almost always, the answer is two simple structures that help each other.
---
## The idea
A library has the same books in two orders: on the shelves by topic, and in a catalogue by title. Each order answers one question quickly. When a new book arrives, both must be updated.

That is the whole secret: **every question that must be fast gets the structure that answers it. Then you keep all structures in step.**

## Which structure is fast at what?
| You need | Structure | Cost |
|---|---|---|
| Find by key | dict | O(1) |
| Order of arrival, both ends | `deque` | O(1) |
| Order of use, move from the middle to an end | doubly linked list, `OrderedDict` | O(1) |
| Random item, item at a position | list | O(1) |
| Smallest or largest, again and again | heap | O(log n) |
| Value at an earlier time | sorted list and `bisect` | O(log n) |
| Beginning of a word | trie | O(length) |

Pick one row for each method in the question. If two rows are needed, use both.

## Five steps
@steps
1. **Write down the methods and how often each one is called.** Many reads and few writes? Then the write may be slower.
2. **Start with the simplest version.** One dict or one list. Say which method is too slow.
3. **Add a structure for the slow method.**
4. **Say the rule that must always hold.** "`at[x]` is always the position of x in the list." Check after each method that it is still true.
5. **Test the borders.** Empty, full, the same key twice, remove the last one.
@end

@trick Say the rule aloud
The rule that always holds is called an **invariant**. If you say it before you write, you notice by yourself when a line breaks it. Interviewers like this very much.
@end

## Worked example: a set with a random item
@ladder random_set

@dry random_set

@trick Swap with the last one
To remove from a list in O(1), put the last item into the gap and shorten the list. It works whenever the order is not important.
@end

## Worked example 2: find the squares
@ladder detect_squares

@dry detect_squares

## A clean class in Python
```python run What a good answer looks like
class Inventory:
    """Counts items. Rule: no item is stored with the count 0."""

    def __init__(self):
        self._count = {}                         # created here, not in the class body

    def add(self, item, n=1):
        if n <= 0:
            raise ValueError("n must be positive")
        self._count[item] = self._count.get(item, 0) + n

    def take(self, item):
        """Returns whether the item was there."""
        if item not in self._count:
            return False
        self._count[item] -= 1
        if not self._count[item]:
            del self._count[item]                # keep the rule
        return True

    def __len__(self):
        return len(self._count)

shop = Inventory()
shop.add("pen", 2)
print(shop.take("pen"), shop.take("pen"), shop.take("pen"), len(shop))
```

One sentence about the rule, clear names, and a helper with `_` for everything that is used twice. That is enough. Do not build five classes.

## Common mistakes
- **Two structures that do not agree.** Every change must touch both.
- **A list in the class body.** All objects share it.
- **Hiding an O(n) step:** `x in list`, `list.remove`, `min(dict)`, `list(set)`.
- **Starting to write before the methods are clear.** Ask what `get` returns for a missing key.

## Practise
{{random_set}} {{min_stack}} {{time_map}} {{detect_squares}}
