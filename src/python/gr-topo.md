title: What comes first
lead: Tasks with conditions need an order. Take what is free, cross it off, and see what becomes free. This is topological sort.
---
## The idea
You get dressed. Socks come before shoes, a shirt before a jacket. Anything without an open condition can be next. After each piece, look at what has just become possible.

@graph Arrows show what must come first
node shirt 50 40
node jacket 190 40
node socks 50 120
node shoes 190 120
node trousers 50 200
edge shirt jacket ->
edge socks shoes ->
edge trousers shoes ->
@end

## The template: topological sort
```python Topological sort
from collections import deque

after = {x: [] for x in nodes}
open_ = {x: 0 for x in nodes}
for first, then in edges:
    after[first].append(then)
    open_[then] += 1

q = deque(x for x in nodes if open_[x] == 0)      # nothing open
order = []
while q:
    x = q.popleft()
    order.append(x)
    for y in after[x]:
        open_[y] -= 1                             # one condition less
        if open_[y] == 0:
            q.append(y)
# len(order) < len(nodes)  ->  there is a circle
```

## Worked example: in which order do you take the courses?
@ladder course_order

@dry course_order

@trick The length tells you about circles
If the order is shorter than the number of nodes, some nodes wait for each other for ever. So the same code answers "is it possible?" and "in which order?".
@end

@trick Draw the arrow in the direction of time
`[a, b]` means "b before a", so the arrow goes from b to a. Half of all mistakes here come from the wrong direction. Write it down before you code.
@end

## Worked example 2: an unknown alphabet
@ladder alien_order

@dry alien_order

## Go deeper
### The other way: depth first
Visit everything that a node needs, then write down the node. This is what [backpropagation](#gr-ai) uses.

```python run Order with depth first, and how to see a circle
def order(needs):
    """needs[x]: what must come before x."""
    out, state = [], {}
    def visit(x):
        if state.get(x) == "done":
            return
        if state.get(x) == "open":
            raise ValueError(f"circle at {x}")
        state[x] = "open"
        for y in needs.get(x, []):
            visit(y)
        state[x] = "done"
        out.append(x)
    for x in needs:
        visit(x)
    return out

print(order({"train": ["clean", "config"], "clean": ["load"], "report": ["train"]}))
```

### How long does everything take?
If free tasks can run **at the same time**, the total time is the longest chain. Go through the order and keep for each task the latest end of its conditions.

```python run The end time of a pipeline
def finish(takes, needs, order):
    end = {}
    for x in order:
        end[x] = max((end[y] for y in needs.get(x, [])), default=0) + takes[x]
    return end

takes = {"load": 2, "clean": 3, "config": 1, "train": 10, "report": 1}
needs = {"clean": ["load"], "train": ["clean", "config"], "report": ["train"]}
print(finish(takes, needs, ["load", "config", "clean", "train", "report"]))
```

Airflow, make and dbt work like this.

### The longest way in a grid
@ladder increasing_path

@dry increasing_path

## Common mistakes
- **The wrong direction** of the arrows.
- **Nodes without any edge** are forgotten. Start with all nodes, not only with those in the edges.
- **Duplicate edges.** Count them twice and lower them twice, or remove them first. Both are fine, mixing is not.

## Practise
{{course_order}} {{can_finish}} {{alien_order}} {{increasing_path}}
