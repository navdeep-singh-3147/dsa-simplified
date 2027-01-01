title: Build and merge lists
lead: When the result grows node by node, a dummy node and a tail do all the work.
---
## The idea
You hang train cars behind each other. You always stand at the last car and hang the next one on it. To have a last car from the start, you begin with an empty engine. That is the **dummy** node. `tail` is the place where you stand.

```python The template
dummy = tail = ListNode(0)
while ...:
    tail.next = ...            # hang on one node
    tail = tail.next           # go to the new end
return dummy.next              # without the engine
```

## Worked example 1: merge two sorted lists
@ladder merge_lists

@dry merge_lists

@trick Attach the whole rest at once
`tail.next = a or b` takes the list that is not empty. In an array you would copy item by item. Here it is one arrow.
@end

## Worked example 2: add two numbers
@ladder add_numbers

@dry add_numbers

## Worked example 3: first, last, second, ...
**Task.** Reorder the list so that it takes nodes from both ends in turn.

This joins all three patterns of the topic.

@ladder reorder

@dry reorder

## Worked example 4: sort a linked list
Merge sort fits linked lists well: find the middle, sort both halves, merge. It is O(n log n), and the merge needs no extra list. Quicksort and heapsort need positions, which a linked list does not have.

@ladder sort_list

@dry sort_list

@trick First middle or second middle?
To cut a list into two halves, you need the **first** middle. Start `fast` at `head.next`. Otherwise a list with two nodes is never cut, and the recursion does not end.
@end

To merge **many** sorted lists, use a [heap](#hp-merge).

## Common mistakes
- **Forgetting `tail = tail.next`.** Then each new node replaces the one before.
- **Returning `dummy`.** The result starts at `dummy.next`.
- **Not cutting the first half.** The old arrow builds a circle.
- **Forgetting the last carry** when you add numbers.

## Practise
{{merge_lists}} {{add_numbers}} {{reorder}} {{sort_list}}
