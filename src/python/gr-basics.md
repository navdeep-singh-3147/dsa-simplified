title: How graphs work
lead: Nodes and edges. Cities and roads, people and friendships, courses and conditions. The skill is to see the graph in the question.
---
## The idea
A graph has **nodes** (things) and **edges** (connections between them). A tree is a special graph: it has no circles, and there is exactly one way between two nodes.

@graph Five cities and the roads between them | hi=A
node A 30 80
node B 130 30
node C 130 130
node D 240 30
node E 240 130
edge A B
edge A C
edge B D
edge C E
edge B C
edge D E
@end

| Word | Meaning | Example |
|---|---|---|
| Directed | The edge has an arrow, you can go only one way | "Course A before course B" |
| Undirected | You can go both ways | Friends, roads |
| Weight | The edge has a number | Minutes, price |
| Circle (cycle) | A way that comes back to its start | A, B, C, A |
| Connected part | Nodes that reach each other | One island |

`V` or `n` is the number of nodes, `E` the number of edges.

## Store it: a dict of neighbours
The question mostly gives you a list of edges. You need the opposite: for a node, all its neighbours. So build this first.

```python run From edges to neighbours
from collections import defaultdict

edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E"), ("B", "C"), ("D", "E")]

near = defaultdict(list)
for a, b in edges:
    near[a].append(b)
    near[b].append(a)            # leave this line out for a directed graph
print(dict(near))
```

| Way to store | Neighbours of a node | Is there an edge a to b? | Memory |
|---|---|---|---|
| Dict or list of neighbours | fast | slow with lists, fast with sets | O(n + E) |
| Matrix n × n | O(n) | O(1) | O(n²) |

Real graphs have few edges for each node. So the dict is almost always right.

## Walk through a graph
There are two ways. Both visit each node once and cost O(n + E). Only the next waiting node is different.

```python The one template
todo, seen = deque([start]), {start}
while todo:
    x = todo.popleft()               # breadth first. With todo.pop() it is depth first
    for y in near[x]:
        if y not in seen:
            seen.add(y)              # mark it when you add it
            todo.append(y)
```

@trick Stack or queue, the rest is the same
`pop()` makes it depth first, `popleft()` makes it breadth first. For "the fewest steps" you need the queue.
@end

The next page, [depth first and breadth first](#gr-walk), shows both in detail: groups, circles, copies and all paths.

## The graph is often hidden
| The question says | Nodes | Edges |
|---|---|---|
| A grid with land and water | cells | cells that touch |
| Change one letter at a time | words | words with one different letter |
| Course a needs course b | courses | b to a |
| Accounts that share an email | accounts | a shared email |
| A lock with four wheels | the 10,000 numbers | one turn of one wheel |
| A neural network | values | "is used in" |

@say The first two minutes
"The nodes are ..., and there is an edge when ... . It is directed or undirected. The edges have weights or not. So I use ... ." Say these four points before you write code.
@end

## Common mistakes
- **No set of seen nodes.** With a circle, the walk never ends.
- **Only one direction stored** for an undirected graph.
- **Assuming that everything is connected.** Start a walk from every node that was not seen.
- **A list for `seen`.** Use a set.
