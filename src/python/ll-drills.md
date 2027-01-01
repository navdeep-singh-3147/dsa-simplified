title: Code drills for linked lists
lead: Twelve short exercises. Draw boxes and arrows on paper for each one.
---
@html
<div id="drillUI" data-topic="Linked lists"></div>
@end

`ll([1, 2])` builds a linked list, `vals(head)` turns it into a Python list, and `ListNode` is already defined.

## What to look for
| In the code | Ask yourself |
|---|---|
| `a.next = ...` | Did somebody remember the old `a.next`? |
| `x.next.next` | Can `x.next` be None? |
| `return head` | Is the head still the first node? |
| `==` between nodes | Should it be `is`? |
