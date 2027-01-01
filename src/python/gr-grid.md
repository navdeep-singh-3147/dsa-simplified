title: Walk over a grid
lead: A grid is a graph without a list of edges. Each cell has up to four neighbours, and you compute them from its position.
---
## The idea
You pour paint on one cell. It flows to all neighbours of the same kind, and from there further. This is called **flood fill**. It visits one connected area.

## The template: flood fill
```python Flood fill
def fill(grid, r, c):
    R, C = len(grid), len(grid[0])
    todo = [(r, c)]
    grid[r][c] = SEEN                                  # mark when you add
    while todo:
        y, x = todo.pop()
        for a, b in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= a < R and 0 <= b < C and grid[a][b] == WANTED:
                grid[a][b] = SEEN
                todo.append((a, b))
```

@trick One tuple for all four directions
Write the four neighbours once as a tuple of pairs. Do not write four `if` blocks. For eight directions, use two loops over `(-1, 0, 1)` and skip `(0, 0)`.
@end

## Worked example 1: count the islands
@ladder num_islands

@dry num_islands

With the same walk you can also measure: the size of the largest island, the length of the coast, or the number of different shapes.

### How large is it?
The same walk can return a number.

@ladder max_island

@dry max_island

## Worked example 2: it spreads every minute
Here the **time** matters. So use a queue, and start from all rotten oranges together.

@ladder rotting_oranges

@dry rotting_oranges

@trick Several starts at once
Put all starts into the queue before the loop. Then every cell gets the distance to its **nearest** start, in one walk.
@end

## Worked example 3: start from the goal
@ladder pacific_atlantic

@dry pacific_atlantic

@trick Turn the question around
"From which cells can I reach the border?" is slow, cell by cell. "Which cells can the border reach backwards?" is one walk. Use it for surrounded regions, closed islands and exits of a maze too.
@end

## Worked example 4: the nearest one
@ladder nearest_zero

@dry nearest_zero

@trick Many starts at once
Put all starts into the queue before the loop. It is as if one extra node were connected to all of them. So it costs the same as one search.
@end

## Worked example 5: what can get out?
@ladder surrounded

@dry surrounded

## Common mistakes
- **No check for negative indexes.** `grid[-1]` does not fail in Python. It reads the last row.
- **Recursion on large grids.** More than about 1,000 open calls raise an error.
- **Mixing up row and column.** Use `r, c` or `y, x`, always in this order.
- **Marking too late.** Then cells are added several times.

## Practise
{{num_islands}} {{rotting_oranges}} {{pacific_atlantic}} {{nearest_zero}} {{surrounded}} {{max_island}}
