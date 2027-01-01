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
Searching each word alone repeats the same beginnings. Put the words into a trie, and walk through the grid and the trie at the same time: [Find many words in a grid](#ti-search).

### Sudoku
@ladder solve_sudoku

@dry solve_sudoku

@trick The hardest place first
Always continue where the **fewest** options are left. Dead ends then come early, when little work is lost. This rule alone often makes a search a thousand times faster.
@end

## Common mistakes
- **Not restoring the cell** on every way out. Store the result of the calls first, restore, then return.
- **Marking a cell for ever**, as in flood fill. Here another path may need it.
- **Testing queens in a loop.** Three sets do it in O(1).

## Practise
{{word_search}} {{n_queens}} {{solve_sudoku}}
