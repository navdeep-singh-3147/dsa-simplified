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

## Worked example 3: the largest square
@ladder max_square

@dry max_square

@trick One row and column too many
With an extra row and column of zeros, the border needs no `if`. The cell `(r, c)` of the grid is then `t[r + 1][c + 1]`.
@end

### Blocked cells, and a triangle
```python run Two small changes
def paths_with_walls(grid):
    row = [1] + [0] * (len(grid[0]) - 1)
    for line in grid:
        for c, wall in enumerate(line):
            row[c] = 0 if wall else row[c] + (row[c - 1] if c else 0)      # a wall: no way leads here
    return row[-1]

def triangle(rows):
    best = rows[-1][:]                       # from the bottom to the top: no special borders
    for row in reversed(rows[:-1]):
        best = [x + min(a, b) for x, a, b in zip(row, best, best[1:])]
    return best[0]

print(paths_with_walls([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), triangle([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]))
```

## When does it not work?
If you may also go up and left, there is no order in which all needed cells are finished. Then it is a graph: [fewest steps](#gr-bfs) or [lowest cost](#gr-weight).

## Common mistakes
- **`[[0] * C] * R`.** One change changes all rows.
- **Negative indexes.** `t[-1][c]` reads the last row without an error.
- **The first row and column** with the wrong start value.

## Practise
{{unique_paths}} {{min_path_sum}} {{max_square}}
