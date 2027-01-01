title: Build your own stack or queue
lead: Small class problems. The trick is always to store a little more, or to move items only when you must.
---
## The idea
The question gives you methods and a cost for each one, usually O(1). You choose what the object stores. Ask yourself: **which question is too slow now, and what could I have written down earlier?**

## Worked example 1: a stack with a minimum
@ladder min_stack

@dry min_stack

@trick Store the answer with the item
Below an item nothing changes while it is there. So the minimum (or maximum, or sum) up to this item can be written next to it once, and it stays correct.
@end

## Worked example 2: a queue from two stacks
@ladder queue_two_stacks

@dry queue_two_stacks

@say What "amortized O(1)" means
"One pop can take n steps, when the second stack is empty. But each item moves only once in its whole life. So n calls together take O(n) steps, and one call takes O(1) on average." Say both numbers, the worst single call and the average.
@end

## Go deeper: a ring buffer
A queue with a **fixed size**, in one list. Two numbers say where it starts and how many items it has. When you reach the end of the list, you go on at the start with `%`. Audio, logs and replay buffers for training work like this.

```python run A queue with a fixed size
class Ring:
    def __init__(self, size):
        self.data = [None] * size
        self.start = self.count = 0

    def push(self, x):
        if self.count == len(self.data):
            return False                                    # full
        self.data[(self.start + self.count) % len(self.data)] = x
        self.count += 1
        return True

    def pop(self):
        x = self.data[self.start]
        self.start = (self.start + 1) % len(self.data)
        self.count -= 1
        return x

r = Ring(3)
for x in "abcd":
    print(r.push(x), end=" ")
print(r.pop(), r.push("d"), r.data)
```

@trick Store the count, not two ends
If you store only `start` and `end`, then a full and an empty ring look the same. With `start` and `count` there is no such problem.
@end

## Common mistakes
- **One variable for the minimum.** When the minimum is removed, you do not know the next one.
- **Moving items too early** in the queue. Move them only when the second stack is empty.
- **`pop` or `top` on an empty object.** Ask what should happen.

## Practise
{{min_stack}} {{queue_two_stacks}}
