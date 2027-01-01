title: Slow and fast pointers
lead: Two names walk through the same list at different speed, or with a gap between them. So you find the middle, the end or a circle in one walk.
---
## The idea
Two friends run on the same road. One is twice as fast. When the fast one arrives, the slow one is exactly halfway. If the road is a circle, the fast one overtakes the slow one sooner or later.

| You want | Start | Move |
|---|---|---|
| The middle | both at the head | 1 step and 2 steps |
| A circle | both at the head | 1 step and 2 steps, until they meet |
| n from the end | one is n steps ahead | both 1 step |

## The template
```python Slow and fast
slow = fast = head
while fast and fast.next:       # both checks are needed
    slow = slow.next
    fast = fast.next.next
```

Why both checks? With an even count, `fast` becomes None. With an odd count, `fast` is the last node, and `fast.next` is None.

## Worked example 1: the middle
@ladder middle_node

@dry middle_node

## Worked example 2: is there a circle?
@ladder has_cycle

@dry has_cycle

@trick Why they always meet
Inside the circle, look at the distance from `fast` to `slow`. It gets smaller by exactly 1 in each round. So it becomes 0, and `fast` never jumps over `slow`.
@end

## Worked example 3: n from the end
**Task.** Remove the n-th node, counted from the end.

@ladder remove_nth

@dry remove_nth

@trick A gap in place of a second walk
Whenever a question says "from the end" and you can only walk forwards, send one pointer ahead by that number.
@end

## Go deeper
### Where does the circle begin?
@ladder cycle_start

@dry cycle_start

### Is it a palindrome?
This one joins two patterns: the middle from this page and the [reversal](#ll-reverse).

@ladder palindrome_list

@dry palindrome_list

### Do two lists meet?
**Task.** Two lists may share the same end. Return the first shared node. Walk through the first list and then continue in the second, and do the same the other way round. Both walks have the same length, so they arrive at the shared node together.

```python run First shared node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def shared(a, b):
    x, y = a, b
    while x is not y:
        x = x.next if x else b        # at the end, go on in the other list
        y = y.next if y else a
    return x                          # the shared node, or None

end = ListNode(8, ListNode(9))
print(shared(ListNode(1, ListNode(2, end)), ListNode(5, end)).val)
print(shared(ListNode(1), ListNode(2)))
```

## Common mistakes
- **Only `while fast.next`.** It fails on an empty list and when `fast` becomes None.
- **Comparing values.** Two nodes with the value 1 are not the same node.
- **The wrong middle.** For an even count, this template gives the second middle.

## Practise
{{middle_node}} {{has_cycle}} {{remove_nth}} {{cycle_start}} {{palindrome_list}}
