title: Which pattern do I use?
lead: Two questions decide almost everything: what do you want to know, and do the edges have weights?
---
## Ask these questions, from top to bottom
@choose
col: Who belongs together? | Islands, groups, "can I reach it".
gr-grid | Walk over a grid | Stack or queue, mark each cell
gr-union | Union-find | Edges arrive one by one
col: What is the shortest way? | Fewest steps, least time, lowest price.
gr-bfs | Breadth first | Every step costs the same
gr-weight | Dijkstra | Different costs, none negative
gr-weight | Rounds over all edges | A limit of steps, or negative costs
col: What comes first? | Conditions, dependencies, pipelines.
gr-topo | Topological sort | Count the open conditions
gr-ai | Backpropagation | The same order, backwards
@end

## Clue words
| Words in the question | First idea |
|---|---|
| "islands", "regions", "fill" | [Walk over a grid](#gr-grid) |
| "minutes until all", "nearest" | [Breadth first from several starts](#gr-grid) |
| "fewest steps", "shortest" without costs | [Breadth first](#gr-bfs) |
| "two teams", "two groups" | [Two colours](#gr-bfs) |
| "before", "depends on", "order" | [Topological sort](#gr-topo) |
| "cheapest", "least time" | [Dijkstra](#gr-weight) |
| "is there a circle", "copy a graph", "all paths" | [Depth and breadth first](#gr-walk) |
| "negative", "between every two" | [More shortest ways](#gr-short) |
| "connect all for the lowest price" | [The cheapest network](#gr-mst) |
| "critical connection", "everybody can reach everybody" | [Weak points](#gr-deep) |
| "at most k stops" | [k + 1 rounds](#gr-weight) |
| "same person", "connected after each step" | [Union-find](#gr-union) |
| "importance of a page", "gradient" | [Graphs in ML](#gr-ai) |

## The shortest way: which algorithm?
| Edges | Algorithm | Cost |
|---|---|---|
| All cost the same | Breadth first | O(n + E) |
| Costs 0 or 1 | Breadth first with a deque: 0 to the front, 1 to the end | O(n + E) |
| Any costs, none negative | Dijkstra | O(E log E) |
| Negative costs, or a limit of steps | Bellman-Ford | O(n · E) |
| Between all pairs, few nodes | Floyd-Warshall | O(n³) |
| No circles at all | Topological order, then one pass | O(n + E) |

@trick Never use depth first for the shortest way
Depth first finds **a** way, not the shortest one. This is the most frequent wrong choice in graph questions.
@end

## Four tests for every solution
1. No edges at all.
2. Several separate parts.
3. A circle, and an edge from a node to itself.
4. Start and goal are the same node.
