title: The cheapest network
lead: Connect everything for the lowest total price. Two algorithms, Prim and Kruskal, and both are greedy.
---
## The idea
A village wants electricity in every house. Each possible cable has a price. You do not need two ways to a house, one is enough. So the result has no circle: it is a tree. The cheapest one is called the **minimum spanning tree**.

@graph The cheapest network takes the edges 1, 2 and 3: total 6
node A 40 40
node B 170 40
node C 40 140
node D 170 140
edge A B 1
edge A C 4
edge B C 2
edge B D 7
edge C D 3
@end

Here you take A–B (1), B–C (2) and C–D (3). A–C (4) would close a circle, and B–D (7) too.

## Two greedy ways
| | Prim | Kruskal |
|---|---|---|
| Idea | One network grows, node by node | The cheapest edges first, groups grow together |
| Next step | The node that is closest to the network | The cheapest edge that joins two groups |
| Needs | A heap, or a list of distances | Sorting and [union-find](#gr-union) |
| Good for | Many edges | Few edges, or edges that are already sorted |
| Time | O(E log n), or O(n²) without a heap | O(E log E) |

@trick Not the closest to the start
Prim looks almost like Dijkstra. The difference is one term: Dijkstra compares the **whole way** from the start (`d + w`), Prim only the **last edge** (`w`). The cheapest network does not give the shortest ways.
@end

## Worked example: connect all points
@ladder connect_points

@dry connect_points

## Kruskal, for a list of edges
```python run The cheapest edges first
def cheapest_network(n, edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total, used = 0, []
    for price, a, b in sorted(edges):
        x, y = find(a), find(b)
        if x != y:                           # joins two groups, so no circle
            parent[x] = y
            total += price
            used.append((a, b))
    return (total, used) if len(used) == n - 1 else None

print(cheapest_network(4, [(1, 0, 1), (4, 0, 2), (2, 1, 2), (7, 1, 3), (3, 2, 3)]))
```

### Why is greedy right here?
Split the nodes into any two groups. The cheapest edge between them must be in the best network. If it were not, you could put it in, and remove another edge between the two groups that costs at least as much. Both algorithms only ever take such edges.

## Where you meet it
- **Clustering:** stop Kruskal when k groups are left. This is single-linkage clustering.
- **Water supply:** each house can have its own well for a price. Add one extra node "ground", and connect each house to it with the price of its well. Then it is the normal problem.
- **Networks, roads, pipes.**

```python run Clusters with Kruskal
def clusters(points, k):
    n, group = len(points), list(range(len(points)))
    pairs = sorted((abs(a - b), i, j) for i, a in enumerate(points) for j, b in enumerate(points[:i]))
    for _, i, j in pairs:
        if len(set(group)) == k:
            break
        if group[i] != group[j]:
            old, new = group[i], group[j]
            group = [new if g == old else g for g in group]
    return [[p for p, g in zip(points, group) if g == x] for x in dict.fromkeys(group)]

print(clusters([1, 2, 3, 10, 11, 25], 3))
```

@say "How do you know that it is a spanning tree problem?"
"Everything must be connected, and only the total cost counts, not the length of single ways. So I need n − 1 edges without a circle."
@end

## Common mistakes
- **Dijkstra in place of Prim.** It minimizes something else.
- **Forgetting the check** that n − 1 edges were used. Otherwise a graph with two parts gives a wrong number.
- **All n² edges in memory** when every pair is connected. Use Prim without a heap.

## Practise
{{connect_points}} {{redundant_edge}} {{count_components}}
