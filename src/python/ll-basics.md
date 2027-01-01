title: How linked lists work
lead: Each item knows only the next one. That makes adding and removing cheap, and reading a position slow. Everything else follows from this.
---
## The idea
Think of a treasure hunt. Each note tells you where the next note is. You cannot go directly to note 5. You have to follow the notes one by one. But to add a stop, you only rewrite one note.

@chain 3 7 2 None | hi=3 | The blue node is the head. It is the only one you hold in your hand.

Each **node** has a value and an arrow called `next`. The first node is the **head**. The last one points to `None`.

```python run Build one and walk through it
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = ListNode(3, ListNode(7, ListNode(2)))

node = head
while node:                      # None ends the loop
    print(node.val, end=" -> ")
    node = node.next
print("None")
```

On this site, `ListNode` is already defined in the editor, as on LeetCode. Two helpers make the tests readable: `ll([3, 7, 2])` builds a list, `vals(head)` turns it back into a Python list.

## Linked list or Python list?
| Operation | Python list | Linked list |
|---|---|---|
| Read position i | O(1) | O(n), you must walk |
| Add in front | O(n), all items move | O(1) |
| Add at the end | O(1) on average | O(n), or O(1) if you keep the last node |
| Remove a node you already hold | O(n) | O(1), if you also have the one before it |
| Search a value | O(n) | O(n) |
| Memory for each item | one reference | a whole object with an arrow |

In daily Python you almost never write a linked list. They appear in interviews because they test one thing: can you change arrows without losing the rest? They are also inside real tools, such as the [LRU cache](#de-cache).

## A name is not a node
This is the most important point of the topic.

- `node = node.next` moves the **name**. The list does not change.
- `node.next = x` changes the **list**. Everybody who holds this node sees it.

```python run Move a name, or change the list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def vals(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out

head = ListNode(1, ListNode(2, ListNode(3)))

node = head
node = node.next            # only the name moves
print(vals(head), node.val)

node.next = None            # the list is cut after 2
print(vals(head))
```

@trick Draw it
Draw boxes and arrows for three nodes before you write code. For each line, draw the new arrow and cross out the old one. Interviewers like to see it, and it finds almost every mistake.
@end

## Insert and remove
Both need the node **before** the place.

```text Insert 5 after node
before     node -> 7
step 1     new.next = node.next       new -> 7
step 2     node.next = new            node -> new -> 7
```

The order matters. If you do step 2 first, the way to 7 is lost.

```text Remove the node after node
before     node -> 7 -> 2
after      node.next = node.next.next       node -> 2
```

## The dummy node
What if you must remove the **first** node? It has no node before it. So you would need an extra `if`. The trick: put a node with any value in front, work with it, and return `dummy.next` at the end.

```python run Remove all nodes with one value
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def vals(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out

def remove_all(head, x):
    dummy = node = ListNode(0, head)
    while node.next:
        if node.next.val == x:
            node.next = node.next.next      # stay here, the next one may also be x
        else:
            node = node.next
    return dummy.next

print(vals(remove_all(ListNode(1, ListNode(1, ListNode(2, ListNode(1)))), 1)))
```

@trick Dummy node
Use it whenever the first node can change: when you remove, merge, or build a list step by step. It removes the special case for the head.
@end

## Doubly linked lists
Each node also has an arrow `prev` to the node before it. Then you can remove a node with O(1) when you hold only that node. The price is a second arrow that you must keep correct. The LRU cache uses this, together with a dict.

## Common mistakes
- **Losing the rest.** Store `node.next` before you change it.
- **`None.next`.** Before `node.next.next`, check that `node.next` exists.
- **Comparing values when you mean nodes.** Use `is` for "the same node".
- **Returning the wrong node.** After a loop, `head` or `node` is often None. Return `dummy.next` or `prev`.
- **Building a circle by accident.** When you cut a list, set the last arrow to None.
