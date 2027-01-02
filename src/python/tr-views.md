title: Views of a tree
lead: From the side, from above, around the edge, in zigzag. All of them are one normal walk plus one piece of information for each node.
---
## The idea
Take photos of a tree from different sides. The tree does not change. You only decide which leaves are in the picture. In code: give each node a **place** (row, column, number), then choose.

| View | What you keep |
|---|---|
| Left or right side | The first or the last node of each level |
| From above | The first node of each column |
| From below | The last node of each column |
| Zigzag | Every second level turned around |
| Around the edge | Left edge, leaves, right edge |
| Width | The first and the last number of each level |

The side views are on the page [Level order traversal](#tr-bfs).

## Worked example 1: zigzag
@ladder zigzag

@dry zigzag

@trick Change the output, not the walk
Do the normal walk. Turn, cut or choose at the end. Solutions that change the walk itself are long and mostly wrong.
@end

## Worked example 2: column by column
@ladder vertical_order

@dry vertical_order

### From above and from below
Without a rule for equal places, a level order is enough. Nodes come from top to bottom, so the first one in a column is seen from above, the last one from below.

```python run Top view and bottom view
def views(root):
    top, bottom, level = {}, {}, [(0, root)]
    while level:
        for c, n in level:
            top.setdefault(c, n.val)         # keep the first
            bottom[c] = n.val                # keep the last
        level = [(c + d, k) for c, n in level for d, k in ((-1, n.left), (1, n.right)) if k]
    return [top[c] for c in sorted(top)], [bottom[c] for c in sorted(bottom)]

print(*views(tree([1, 2, 3, 4, 5, 6, 7])), sep="\n")
```

@trick setdefault keeps the first, = keeps the last
`d.setdefault(k, v)` writes only if the key is new. `d[k] = v` always writes. So "first" and "last" are one word apart.
@end

## Worked example 3: the width
@ladder max_width

@dry max_width

## Go deeper: around the edge
**Task.** Walk around the tree: down the left edge, over the leaves, up the right edge. No node twice.

Split it into three simple parts. Leaves are left out of both edges, so nothing appears twice.

```python run Boundary of a tree
def boundary(root):
    leaf = lambda n: not n.left and not n.right

    def edge(n, first, second):              # one side, without the leaf
        out = []
        while n and not leaf(n):
            out.append(n.val)
            n = getattr(n, first) or getattr(n, second)
        return out

    def leaves(n):
        if not n:
            return []
        return [n.val] if leaf(n) else leaves(n.left) + leaves(n.right)

    if leaf(root):
        return [root.val]
    return ([root.val] + edge(root.left, "left", "right") + leaves(root)
            + edge(root.right, "right", "left")[::-1])

print(boundary(tree([1, 2, 3, 4, 5, 6, None, None, None, 7, 8, 9, 10])))
```

@say When a task has many parts
"I split it: left edge, leaves, right edge from below. Each part is a small function, and I make sure that no node belongs to two of them." Interviewers want to see exactly this.
@end

## Common mistakes
- **The right view is not "always go right".** A deep left side can be visible.
- **A leaf counted twice** in the boundary.
- **Empty places stored as nodes.** Use numbers.
- **Negative columns** as list indexes. Use a dict.

## Practise
{{zigzag}} {{vertical_order}} {{max_width}} {{right_side}}
