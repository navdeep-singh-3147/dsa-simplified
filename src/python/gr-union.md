title: Union-find
lead: Groups that grow together. Each group has one leader, and two questions are almost free: who is my leader, and join these two.
---
## The idea
Clubs merge. Every member knows one person above, and at the top is the boss. Are two people in the same club? Ask both for their boss. When two clubs merge, only one boss gets a new boss. Nobody else has to be told.

@graph Two groups: 3 is the leader of 1, 2 and 3, and 5 is the leader of 4 and 5 | hi=3 5
node 1 30 120
node 2 130 120
node 3 80 40
node 4 220 120
node 5 220 40
edge 1 3 ->
edge 2 3 ->
edge 4 5 ->
@end

## The template
```python Learn these lines by heart
parent = list(range(n))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]      # make the path shorter
        x = parent[x]
    return x

def join(a, b):
    a, b = find(a), find(b)
    if a == b:
        return False                       # already together
    parent[a] = b
    return True
```

Two small improvements make it almost O(1) for each call: shorter paths (above), and always hanging the smaller group below the larger one. With the first one alone it is already fast enough for every interview.

@trick Join the leaders, not the nodes
`parent[find(a)] = find(b)`. If you write `parent[a] = b`, you tear `a` out of its old group and lose the others.
@end

## Worked example 1: how many groups?
@ladder count_components

@dry count_components

## Worked example 2: which edge closes a circle?
@ladder redundant_edge

@dry redundant_edge

## Worked example 3: the same person
@ladder accounts_merge

@dry accounts_merge

@trick Names in place of numbers
If the items are texts or cells, use a dict: `parent.setdefault(x, x)` at the start of `find`. Then you do not have to number them first.
@end

## Union-find or a simple walk?
| Situation | Better |
|---|---|
| The graph is complete, one question | Walk (depth or breadth first) |
| Edges arrive one by one, questions in between | Union-find |
| You need the way, or the distance | Walk |
| Edges are also **removed** | Go backwards in time: removing becomes joining |
| Very many pairs "these two are the same" | Union-find |

@say For a data role
"This is how I would remove near-duplicates from a training set. First I find similar pairs, for example with MinHash or embeddings. Then union-find turns the pairs into groups, and I keep one document of each group."
@end

## Common mistakes
- **`parent[a] = b`** without `find`.
- **Comparing `parent[a] == parent[b]`.** Compare `find(a) == find(b)`.
- **Counting leaders with `set(parent)`.** Some entries still point to an old leader. Use `find` for each, or count down at every join.

## Practise
{{count_components}} {{redundant_edge}} {{accounts_merge}}
