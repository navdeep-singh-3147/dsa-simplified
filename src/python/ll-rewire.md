title: Rewire and copy
lead: Move nodes to another place, remove groups, cut a circle, copy a list with extra pointers. Draw the arrows first, then write one line for each arrow.
---
## The idea
A train with wagons. To move a wagon, you open two couplings and close two others. If you open one before you hold the rest of the train, it rolls away.

@steps
1. **Draw** four boxes: before, the node, the next one, the rest.
2. **Number the arrows** that change.
3. Write each arrow as one line. Begin with the arrow that **saves** the rest.
4. Use a **dummy** in front, if the first node can change.
@end

@chain 1 2 3 4 5 | hi=2,3,4 | Turn around only the part from place 2 to place 4. The nodes 1 and 5 stay, but 1 gets a new neighbour.

## Worked example 1: reverse a part
@ladder reverse_between

@dry reverse_between

@trick Move to the front
In place of turning every arrow, take the next node and put it at the front of the part. Three arrows for each node, and the list is never broken. The same move works for an LRU list.
@end

### Swap neighbours
Pairs of two are the small brother of [groups of k](#ll-reverse).

```python run 1 2 3 4 5 becomes 2 1 4 3 5
def swap_pairs(head):
    dummy = before = ListNode(0, head)
    while before.next and before.next.next:
        a, b = before.next, before.next.next
        before.next, a.next, b.next = b, b.next, a       # three arrows
        before = a
    return dummy.next

print(vals(swap_pairs(ll([1, 2, 3, 4, 5]))))
```

## Worked example 2: copy a list with random pointers
@ladder copy_random

@dry copy_random

@trick old to new
One dictionary from each old object to its copy. First make all copies, then connect them. This solves every "copy this structure" task, also with circles.
@end

## Worked example 3: remove whole groups
@ladder remove_repeated

@dry remove_repeated

### Keep one of each
```python run Remove duplicates, but one stays
def unique(head):
    node = head
    while node and node.next:
        if node.val == node.next.val:
            node.next = node.next.next       # do not move on: there can be a third one
        else:
            node = node.next
    return head

print(vals(unique(ll([1, 1, 1, 2, 3, 3]))))
```

## Worked example 4: split and join
@ladder odd_even

@dry odd_even

### Smaller ones first
Two dummies, two tails, and a join at the end. The order inside both groups stays.

```python run Partition around x
def partition(head, x):
    small = a = ListNode()
    large = b = ListNode()
    while head:
        if head.val < x:
            a.next = a = head
        else:
            b.next = b = head
        head = head.next
    b.next, a.next = None, large.next        # first close the end, then join
    return small.next

print(vals(partition(ll([1, 4, 3, 2, 5, 2]), 3)))
```

## Worked example 5: rotate
@ladder rotate_list

@dry rotate_list

@say Before you write any line
"The first node can change, so I use a dummy. I hold `before`, the node before the part. Let me draw the three arrows." A small drawing is worth more than five minutes of trying.
@end

## Common mistakes
- **Changing `cur.next` before you saved it.** The rest is lost.
- **Moving on after you removed a node.** The new next node is not checked yet.
- **Forgetting `None` at the end** of the last list. You get a circle.
- **The value as key** when you copy. Two nodes can have the same value.

## Practise
{{reverse_between}} {{copy_random}} {{remove_repeated}} {{odd_even}} {{rotate_list}} {{reverse_k}}
