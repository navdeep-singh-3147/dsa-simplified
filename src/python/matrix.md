title: Matrix problems
lead: A matrix is a list of rows. The ideas are easy, but the indexes are not. These tricks keep them under control.
---
## The basics
```python run Rows, columns and a safe copy
m = [[1, 2, 3],
     [4, 5, 6]]
rows, cols = len(m), len(m[0])
print(rows, cols, m[1][2])          # row first, then column
print([row[1] for row in m])        # column 1
print([list(c) for c in zip(*m)])   # rows become columns
copy = [row[:] for row in m]        # copy each row
grid = [[0] * cols for _ in range(rows)]
```

@trick Use r and c, never i and j
`m[r][c]` reads as "row, column". With `i` and `j` people swap the two and cannot find the bug.
@end

@trick zip(*m) turns rows into columns
`*m` passes each row as its own argument, and `zip` takes one item from each. The result holds tuples, so use `list(c)` if you need lists.
@end

## Worked example 1: Rotate Image
**Task.** Turn a square grid by 90 degrees clockwise, in place.

@ladder rotate_image

**Watch the best solution run:**

@trace rotate_image.py | Rotate Image
ptr m: r=r if 'row' not in locals() else None, c=c if 'row' not in locals() else None
hide: n, row
run: rotate_image([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) | 3 × 3
run: rotate_image([[1, 2], [3, 4]]) | 2 × 2
---
def rotate_image(m):
    n = len(m)
    for r in range(n):
        for c in range(r + 1, n):
            m[r][c], m[c][r] = m[c][r], m[r][c]     #: Transpose: swap row {r}, column {c} with row {c}, column {r}.
    for row in m:
        row.reverse()                               #: Reverse one row: {row}
@end

@trick Start the inner loop at r + 1
If `c` starts at 0, each pair is swapped twice, and the grid ends as it began. With `r + 1` you visit only the cells above the diagonal.
@end

**Other turns:**

| Turn | Steps |
|---|---|
| 90° clockwise | transpose, then reverse each row |
| 90° anticlockwise | transpose, then reverse the order of the rows |
| 180° | reverse the order of the rows, then each row |

If a new grid is allowed, one line is enough: `[list(row) for row in zip(*m[::-1])]`.

## Worked example 2: Spiral Matrix
**Task.** Read all values in a spiral.

@ladder spiral

**Watch the best solution run:**

@trace spiral.py | Spiral Matrix
hide: r, c
run: spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) | 3 × 3
run: spiral([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) | One row left in the middle
run: spiral([[1], [2], [3]]) | One column
---
def spiral(m):
    out = []
    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1   #: Four walls around the whole grid.
    while top <= bottom and left <= right:
        out += [m[top][c] for c in range(left, right + 1)]
        top += 1                                #: Read the top row from left to right. The top wall moves to row {top}.
        out += [m[r][right] for r in range(top, bottom + 1)]
        right -= 1                              #: Read the right column downwards. The right wall moves to column {right}.
        if top <= bottom:                       #: There is still a row between the walls. || No row is left. Without this check, the row would be read twice.
            out += [m[bottom][c] for c in range(right, left - 1, -1)]
            bottom -= 1                         #: Read the bottom row from right to left. The bottom wall moves to row {bottom}.
        if left <= right:                       #: There is still a column between the walls. || No column is left. Stop here.
            out += [m[r][left] for r in range(bottom, top - 1, -1)]
            left += 1                           #: Read the left column upwards. The left wall moves to column {left}.
    return out                                  #: The walls have crossed.
@end

@trick Check the walls again before the way back
After the top row and the right column, the middle may be a single row or column. Without the two `if` lines you read it twice. Always test a 1 × 3 and a 3 × 1 grid.
@end

## Read first, write later
In Set Matrix Zeroes, a zero makes its row and column zero. If you write during the first pass, the new zeroes create more zeroes. So collect the rows and columns first, then write. The [problem set](#problems) has it.

## Visit neighbours
Many grid questions look at the cells around a cell. A list of directions is safer than four `if` lines:

```python run Neighbours without index errors
def neighbours(m, r, c):
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):      # up, down, left, right
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(m) and 0 <= nc < len(m[0]):       # still inside?
            yield m[nr][nc]

m = [[1, 2, 3],
     [4, 5, 6]]
print(list(neighbours(m, 0, 0)), list(neighbours(m, 1, 1)))
```

@trick Python does not warn about m[-1]
In many languages index −1 is an error. In Python it is the last row, so a missing check gives a wrong answer and no message. Always write `0 <= nr < rows`.
@end

The same loop is the start of graph problems on grids, such as Number of Islands.

## Diagonals and a flat index
- On a diagonal that goes down to the right, `r - c` is the same for all cells.
- On a diagonal that goes down to the left, `r + c` is the same.
- One number for a cell: `k = r * cols + c`. Back again: `r, c = divmod(k, cols)`.

The flat index lets you use binary search on a matrix whose rows continue in sorted order.

## Go deeper: search in a sorted grid
There are two kinds of sorted grids, and people mix them up.

**Kind 1:** each row continues where the last one ended. Then the grid is one long sorted list.

@ladder search_matrix

@dry search_matrix

**Kind 2:** rows and columns are sorted, but a new row may start smaller. Start in the **top right corner**. Everything on the left is smaller, everything below is larger. So each comparison removes a row or a column:

```python run Staircase search, O(R + C)
def staircase(m, target):
    r, c = 0, len(m[0]) - 1              # top right
    while r < len(m) and c >= 0:
        if m[r][c] == target:
            return True
        if m[r][c] > target:
            c -= 1                       # this column is too large
        else:
            r += 1                       # this row is too small
    return False

grid = [[1, 4, 7],
        [2, 5, 8],
        [3, 6, 9]]
print(staircase(grid, 6), staircase(grid, 10))
```

@trick Start where one step up and one step down are different
In the top left corner, both directions get larger, so a comparison tells you nothing. In the top right (or bottom left), one gets smaller and one larger. It is two pointers on a grid.
@end

## Go deeper: all cells change at once
**Task.** In the Game of Life, each new state depends on the old states of 8 neighbours.

@ladder game_of_life

@dry game_of_life

## Go deeper: diagonals
All cells with the same `r + c` lie on one diagonal. Use that sum as a key:

```python run Read a grid along its diagonals
from collections import defaultdict

def diagonals(m):
    lines = defaultdict(list)
    for r, row in enumerate(m):
        for c, x in enumerate(row):
            lines[r + c].append(x)
    return list(lines.values())

print(diagonals([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
```

With `r - c` you get the diagonals in the other direction. The N-Queens and Sudoku problems use the same keys to check rows, columns and diagonals in O(1).

## Go deeper: one key for each row, column and box
@ladder valid_sudoku

@dry valid_sudoku

## An AI example: overlap of two boxes
Object detection compares a predicted box with the true box. **IoU** is the shared area divided by the area of both together. It is a well-known ML coding question, and it is only interval overlap in two directions.

```python run Intersection over union
def iou(a, b):                                   # box = (x1, y1, x2, y2)
    w = min(a[2], b[2]) - max(a[0], b[0])        # overlap in x
    h = min(a[3], b[3]) - max(a[1], b[1])        # overlap in y
    shared = max(0, w) * max(0, h)               # no overlap: 0, not negative
    area = lambda t: (t[2] - t[0]) * (t[3] - t[1])
    total = area(a) + area(b) - shared
    return shared / total if total else 0.0

print(round(iou((0, 0, 4, 4), (2, 2, 6, 6)), 3), iou((0, 0, 1, 1), (5, 5, 6, 6)))
```

@trick max(0, w) and max(0, h) separately
Two boxes that are apart in both directions have a negative `w` and a negative `h`. Their product is positive, so without the two `max` calls you report a false overlap.
@end

## Practise
{{rotate_image}} {{spiral}} {{set_zeroes}} {{search_matrix}} {{game_of_life}} {{valid_sudoku}}
