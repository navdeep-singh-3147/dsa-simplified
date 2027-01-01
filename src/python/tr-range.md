title: Range queries with updates
lead: "The sum from place i to j", while the numbers change all the time. Two trees do this in O(log n): the Fenwick tree and the segment tree.
---
## When do you need this?
| The numbers ... | Use | One question | One change |
|---|---|---|---|
| never change | [Prefix sums](#prefix-sums) | O(1) | O(n) |
| change, questions are rare | A list | O(n) | O(1) |
| change, and sums are asked often | **Fenwick tree** | O(log n) | O(log n) |
| change, and minimum or maximum is asked | **Segment tree** | O(log n) | O(log n) |

For AI and ML roles, this is a rare topic. Read the idea, and learn the Fenwick tree only if you have time.

## The Fenwick tree
A shop writes down its sales. One note holds the sum of a day, one the sum of two days, one of four, one of eight. To get the sum of the first 7 days, you add three notes: 4 + 2 + 1. And when one day changes, only the few notes that contain it must be corrected.

```text Which numbers does each block hold? (places from 1 to 8)
block    1    2     3    4      5    6     7    8
holds    1    1-2   3    1-4    5    5-6   7    1-8
length   1    2     1    4      1    2     1    8          = i & -i, the lowest 1 in binary
```

@ladder range_sum_update

@dry range_sum_update

@trick i & -i is the length of the block
Going **up** to all blocks that contain a number: `i += i & -i`. Going **left** to add a prefix: `i -= i & -i`. Place 0 is never used, otherwise the loop does not end.
@end

### Count smaller numbers on the right
A well-known hard problem. Walk from the right, and keep in a Fenwick tree how often each rank has appeared. "How many smaller ones?" is then a prefix sum.

```python run Count smaller numbers after each place
def smaller_after(nums):
    rank = {x: i for i, x in enumerate(sorted(set(nums)), 1)}
    tree, out = [0] * (len(rank) + 1), []
    for x in reversed(nums):
        i, count = rank[x] - 1, 0
        while i:                             # how many with a smaller rank?
            count += tree[i]
            i -= i & -i
        out.append(count)
        i = rank[x]
        while i < len(tree):                 # note this number
            tree[i] += 1
            i += i & -i
    return out[::-1]

print(smaller_after([5, 2, 6, 1]))
```

## The segment tree
Each node knows the answer for one part of the list. The root knows it for everything, its children for both halves. A question is joined from a few complete parts.

@tree 1 1 2 4 1 2 7 | A segment tree for the minimum of [4, 1, 2, 7]. Each node holds the smaller value of its children.

It is stored in a list, like a [heap](#hp-basics): the children of place `i` are `2i` and `2i + 1`. The numbers themselves are in the second half.

```python run Minimum of a range, with updates
class MinTree:
    def __init__(self, nums):
        self.n = len(nums)
        self.t = [0] * self.n + list(nums)           # the leaves are in the second half
        for i in range(self.n - 1, 0, -1):
            self.t[i] = min(self.t[2 * i], self.t[2 * i + 1])

    def update(self, i, value):
        i += self.n
        self.t[i] = value
        while i > 1:                                 # correct all parents
            i //= 2
            self.t[i] = min(self.t[2 * i], self.t[2 * i + 1])

    def smallest(self, i, j):                        # places i to j - 1
        best, i, j = float("inf"), i + self.n, j + self.n
        while i < j:
            if i % 2:                                # i is a right child: take it, and move on
                best, i = min(best, self.t[i]), i + 1
            if j % 2:                                # j - 1 is a left child: take it
                j -= 1
                best = min(best, self.t[j])
            i, j = i // 2, j // 2                    # one level up
        return best

t = MinTree([4, 1, 2, 7])
print(t.smallest(0, 4), t.smallest(2, 4))
t.update(1, 9)
print(t.smallest(0, 4))
```

Replace `min` by `max`, `+` or `gcd`, and it works for them too. Only the start value changes.

**Change a whole range at once?** Then each node gets a note: "add 5 to everything below me, later". This is called **lazy propagation**. Know the idea. It is almost never asked to be written.

@say When you hear "range" and "update"
"Without updates I would use prefix sums. With updates, a Fenwick tree gives O(log n) for both. If it were the minimum, I would take a segment tree, because a minimum cannot be undone."
@end

## Common mistakes
- **Places from 0** in a Fenwick tree. It starts at 1.
- **Adding the new value** in place of the difference.
- **A Fenwick tree for the minimum.**
- **Using it without updates.** Prefix sums are simpler and faster.

## Practise
{{range_sum_update}} {{range_sum}}
