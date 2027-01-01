title: Words and queens on a board
lead: On a board, a choice changes what is allowed next. Note it at once, and remove the note when you go back.
---
## The idea
You play chess against yourself. You put a queen on the board, look at what is still free, and go on. If you get stuck, you take the last queen off and try the next field. The board must look exactly as before.

## Worked example 1: find a word
@ladder word_search

@dry word_search

@trick Mark in the grid itself
Replace the letter by `#` while the cell is in use. The comparison with the next letter then fails by itself, and you need no set.
@end

@trick Two cheap checks before you start
If the grid does not have enough of some letter, the answer is False at once. And if the **last** letter of the word is rarer in the grid than the first one, search the word backwards. Both are good answers to "can you make it faster?".
@end

## Worked example 2: queens that do not attack
@ladder n_queens

@dry n_queens

@trick Numbers for diagonals
All cells of one diagonal have the same `row - column`, or the same `row + column`. So a set of numbers tells you whether a diagonal is free.
@end

## Go deeper
### Many words in one grid
**Task.** Find all words of a list in the grid. Searching each word alone repeats the same beginnings. Put the words into a [trie](#ti-basics), and walk through the grid and the trie at the same time.

```python run Word Search II
def find_words(grid, words):
    root = {}
    for w in words:
        node = root
        for c in w:
            node = node.setdefault(c, {})
        node["$"] = w
    R, C, out = len(grid), len(grid[0]), []
    def go(r, c, node):
        if not (0 <= r < R and 0 <= c < C) or grid[r][c] not in node:
            return
        letter, node = grid[r][c], node[grid[r][c]]
        if "$" in node:
            out.append(node.pop("$"))           # found: do not find it again
        grid[r][c] = "#"
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            go(a, b, node)
        grid[r][c] = letter
    for r in range(R):
        for c in range(C):
            go(r, c, root)
    return sorted(out)

print(find_words([list("oaan"), list("etae"), list("ihkr")], ["oath", "eat", "rain", "oat"]))
```

### Sudoku
Use a set for each row, each column and each 3 × 3 box. The box of a cell is `(r // 3, c // 3)`. Always fill the empty cell with the **fewest** possible numbers first. That alone makes it hundreds of times faster.

## Common mistakes
- **Not restoring the cell** on every way out. Store the result of the calls first, restore, then return.
- **Marking a cell for ever**, as in flood fill. Here another path may need it.
- **Testing queens in a loop.** Three sets do it in O(1).

## Practise
{{word_search}} {{n_queens}}
