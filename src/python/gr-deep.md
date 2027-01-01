title: Weak points and strong groups
lead: Which connection must not fail? Who depends on each other in a circle? Two famous algorithms with one depth-first walk, or two.
---
@note How important is this?
For AI and ML roles, this is rare. Know the two words, **bridge** and **strongly connected**, and the slow solutions. Learn the fast ones only if the rest of the topic is easy for you.
@end

## Bridges
A road is a bridge if there is no way around it. An edge on a circle always has a way around: the rest of the circle. So bridges are exactly the edges that are on **no** circle.

@graph Only the road from B to D is a bridge | hi=B,D
node A 40 90
node B 150 40
node C 150 140
node D 270 40
edge A B
edge B C
edge C A
edge B D
@end

@steps
1. Walk depth first. Number the nodes in the order of your visit.
2. For each node compute `low`: the smallest number that it, or anything below it, can reach with one edge back.
3. For an edge from x down to y: if `low[y] > number[x]`, then nobody below y can get up without this edge. It is a bridge.
@end

@ladder bridges

@dry bridges

@trick Low is a message from below
Each node tells its parent: "From here, one can get up to number ...". The parent compares this with its own number. So it is an ordinary post-order walk, where the children answer first.
@end

**Critical nodes** (articulation points) use the same numbers: x is critical if `low[y] >= number[x]` for a child y. The start is critical if it has two or more children in the walk.

## Strongly connected parts
In a directed graph, "A can reach B" does not mean that B can reach A. A group where **everybody** can reach **everybody** is a strongly connected part.

@ladder strong_parts

@dry strong_parts

### Why two walks?
@steps
1. The first walk writes a node down when everything that it reaches is finished. So the last one in the list is in a group that **nobody enters** from outside.
2. Turn all arrows. Now nobody can **leave** this group.
3. So a walk from there visits exactly this group. Cross it off, and take the next one from the back of the list.
@end

## Use every edge once
A way that uses every **edge** exactly once is called an Euler path. Do not mix it up with a way that visits every **node** once: that one is very hard.

@ladder itinerary

@dry itinerary

## Where you meet them
| Question | It is |
|---|---|
| Which server cable must not fail? | Bridge |
| Which packages need each other in a circle? | Strong group with more than one node |
| Are there processes that wait for each other for ever? | Strong group: a deadlock |
| How many people must hear the news first, so that all get it? | Groups that nobody enters |
| Can every city reach every other one with one-way roads? | Exactly one strong group |

For the last question, you need no special algorithm: walk from one node with the arrows, and once against them. If both walks reach everybody, the answer is yes.

```python run Is everything strongly connected?
def all_strong(near):
    def reach(edges):
        seen, todo = {0}, [0]
        while todo:
            for y in edges[todo.pop()]:
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
        return len(seen) == len(near)
    back = [[a for a in range(len(near)) if b in near[a]] for b in range(len(near))]
    return reach(near) and reach(back)

print(all_strong([[1], [2], [0]]), all_strong([[1], [2], []]))
```

## Common mistakes
- **Treating the way to the parent as a back edge.** Then nothing is a bridge.
- **`low[y]` in place of `number[y]`** for a visited node. For bridges it mostly works, for critical nodes it is wrong.
- **The first walk's order from the front.** You must start with the node that was finished **last**.

## Practise
{{bridges}} {{strong_parts}} {{itinerary}}
