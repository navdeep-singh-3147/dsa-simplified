title: Ways through a grid
lead: If you can only go right and down, every cell depends on two cells that are already finished.
---
## The idea
You walk through a city with a square street plan, always to the east or the south. To know the number of ways to a crossing, add the ways to the crossing north of it and west of it. Nobody comes from anywhere else.

```python The template
for r in range(R):
    for c in range(C):
        t[r][c] = JOIN(t[r - 1][c], t[r][c - 1], grid[r][c])
```

## Worked example 1: how many ways?
@ladder unique_paths

@dry unique_paths

## Worked example 2: the cheapest way
@ladder min_path_sum

@dry min_path_sum

@trick One row is enough
You only need the row above and the cell on the left. With a single row, `row[c]` is still the value from above, and `row[c - 1]` is already the one from the left: `row[c] = cell + min(row[c], row[c - 1])`.
@end

## Go deeper: the largest square
**Task.** Find the largest square of 1s in a grid. Let `t[r][c]` be the side of the largest square whose **bottom right corner** is this cell. It can be one larger than the smallest of its three neighbours: above, left and diagonal.

```python run Largest square of 1s
def square(grid):
    R, C = len(grid), len(grid[0])
    t, best = [[0] * (C + 1) for _ in range(R + 1)], 0
    for r in range(R):
        for c in range(C):
            if grid[r][c]:
                t[r + 1][c + 1] = 1 + min(t[r][c + 1], t[r + 1][c], t[r][c])
                best = max(best, t[r + 1][c + 1])
    return best ** 2

print(square([[1, 0, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]))
```

@trick One row and column too many
With an extra row and column of zeros, the border needs no `if`. The cell `(r, c)` of the grid is then `t[r + 1][c + 1]`.
@end

## When does it not work?
If you may also go up and left, there is no order in which all needed cells are finished. Then it is a graph: [fewest steps](#gr-bfs) or [lowest cost](#gr-weight).

## Common mistakes
- **`[[0] * C] * R`.** One change changes all rows.
- **Negative indexes.** `t[-1][c]` reads the last row without an error.
- **The first row and column** with the wrong start value.

## Practise
{{unique_paths}} {{min_path_sum}}
