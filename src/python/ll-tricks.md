title: All linked list tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Reverse](#ll-reverse) | Remember the rest, turn the arrow, move both names | O(n), O(1) |
| [Middle](#ll-fast) | Slow 1, fast 2 | O(n), O(1) |
| [Circle](#ll-fast) | They meet, or fast reaches None | O(n), O(1) |
| [n from the end](#ll-fast) | Two pointers with a gap of n | O(n), O(1) |
| [Merge or build](#ll-merge) | Dummy node, tail, attach | O(n), O(1) |
| [Move, copy, cut](#ll-rewire) | Dummy in front, one line for each arrow, `old -> new` to copy | O(n), O(1) |

## Every trick
@@TRICKS Linked lists@@

## Code to write without thinking
```python Reverse, middle, merge
# reverse
prev, cur = None, head
while cur:
    cur.next, prev, cur = prev, cur, cur.next

# second middle
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next

# build
dummy = tail = ListNode(0)
tail.next = node
tail = tail.next
```

## Before you say "done"
1. Empty list, one node, two nodes?
2. Does the last node point to None?
3. Do you return the right node: `prev`, `dummy.next` or `slow`?
4. Did you say that you change the input?
