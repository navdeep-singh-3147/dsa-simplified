title: All graph tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Flood fill](#gr-grid) | New land: count it, then mark the whole island | O(R · C) |
| [Several starts](#gr-grid) | All starts into the queue at once | O(R · C) |
| [Fewest steps](#gr-bfs) | Queue, `dist[y] = dist[x] + 1` | O(n + E) |
| [Two groups](#gr-bfs) | Neighbours get the other colour | O(n + E) |
| [Order](#gr-topo) | Count open conditions, take what has 0 | O(n + E) |
| [Dijkstra](#gr-weight) | Heap with (cost, node). Final when it comes out | O(E log E) |
| [At most k stops](#gr-weight) | k + 1 rounds, read from a copy | O(k · E) |
| [Union-find](#gr-union) | `parent[find(a)] = find(b)` | almost O(1) each |
| [Backpropagation](#gr-ai) | Values forwards, gradients backwards with `+=` | O(n) |
| [Walks](#gr-walk) | Stack or calls: deep. Queue: wide. Mark when you add | O(n + E) |
| [Circle, directed](#gr-walk) | New, open, finished. Meeting an open one is a circle | O(n + E) |
| [Negative costs](#gr-short) | n − 1 rounds over all edges, one more as a test | O(n · E) |
| [All pairs](#gr-short) | Three loops, the stop k is the outer one | O(n³) |
| [Cheapest network](#gr-mst) | Closest to the network, or cheapest edge between two groups | O(E log E) |
| [Bridges](#gr-deep) | `low[y] > number[x]` | O(n + E) |

## Every trick
@@TRICKS Graphs@@

## Code to write without thinking
```python Lines that save time
near = defaultdict(list)                                          # neighbours
for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):     # four directions
    if 0 <= a < R and 0 <= b < C and grid[a][b] == 1: ...
if y not in seen: seen.add(y); q.append(y)                        # mark when you add
parent[x] = parent[parent[x]]                                     # shorter path
d, x = heapq.heappop(heap)                                        # Dijkstra
```

## Before you say "done"
1. Did you say what the nodes and edges are?
2. Directed or not? With costs or not?
3. Several separate parts: do you start from every node?
4. Is every node marked at the moment when it is added?
