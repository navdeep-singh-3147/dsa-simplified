title: Reverse a list
lead: Four lines that every interviewer expects you to write without thinking. They also solve half of the harder problems.
---
## The idea
People stand in a line, and each one points to the next. To turn the line around, each person must point to the one before. You go from person to person. Before you turn an arm, you look where it pointed, or you lose the rest of the line.

You need three names:

- `prev`: the part that is already turned,
- `cur`: the node you work on now,
- `after`: the rest, so that it does not get lost.

## The template
```python Learn this by heart
prev, cur = None, head
while cur:
    after = cur.next        # 1. remember the rest
    cur.next = prev         # 2. turn the arrow
    prev = cur              # 3. the finished part grows
    cur = after             # 4. go on
return prev
```

Read the four lines as a chain: each right side is the left side of the next line. `after = cur.next`, `cur.next = prev`, `prev = cur`, `cur = after`.

## Worked example 1: the whole list
@ladder reverse_list

@dry reverse_list

@trick All in one line
`cur.next, prev, cur = prev, cur, cur.next` does the same. Python reads the whole right side first, so nothing is lost. The order on the left matters: `cur.next` must be changed before `cur` moves.
@end

## With recursion
```python run Reverse with recursion
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def reverse(head):
    if not head or not head.next:
        return head
    new = reverse(head.next)        # the rest is turned
    head.next.next = head           # the node after me points to me
    head.next = None
    return new

node = reverse(ListNode(1, ListNode(2, ListNode(3))))
while node:
    print(node.val, end=" ")
    node = node.next
```

It is short, but each node needs one open call: O(n) space. Python stops at about 1,000 open calls. So prefer the loop, and mention this version.

## Worked example 2: groups of k
**Task.** Turn the list in groups of `k` nodes. A shorter rest stays as it is.

The new part is not the turning. It is connecting each group with the rest.

@ladder reverse_k

@dry reverse_k

@trick Start with the rest in place of None
To turn only a part, begin with `prev = rest`, the node after the part. Then the last arrow of the part is correct without an extra step.
@end

With `k = 2` you get "Swap Nodes in Pairs".

## Common mistakes
- **Returning `head`.** After the loop the old head is the last node. Return `prev`.
- **Forgetting `after`.** The first changed arrow cuts off the rest.
- **Not connecting the ends** when you turn only a part.

## Practise
{{reverse_list}} {{reverse_k}}
