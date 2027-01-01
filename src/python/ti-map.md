title: Which pattern do I use?
lead: First decide whether you need a trie at all. Often a set or a sorted list is enough.
---
## Ask these questions, from top to bottom
@choose
col: Do you ask about beginnings? | Starts with, shortest root, suggestions.
ti-basics | The trie class | Insert, search, starts with
ti-prefix | Stop on the way | The first mark, or ready answers
col: Is a letter unknown? | Dots, several possible letters.
ti-search | Trie and recursion | Try all children at a dot
col: Are the items tokens? | Fixed answers, tokenizers.
ti-ai | Trie of tokens | Allowed next tokens, longest match
@end

## Clue words
| Words in the question | First idea |
|---|---|
| "prefix", "starts with" | [Trie](#ti-basics), or a sorted list with bisect |
| "autocomplete", "suggestions" | [Trie with ready answers](#ti-prefix) |
| "shortest root", "first word that fits" | [Stop at the first mark](#ti-prefix) |
| "`.` can be any letter" | [Trie and recursion](#ti-search) |
| "find many words in a grid" | Trie with [backtracking](#bt-grid) |
| "only these answers are allowed" | [Trie of tokens](#ti-ai) |
| "longest match first", "tokenizer" | [Trie of tokens](#ti-ai) |
| "is the word in the list" | A set |
| "many words in a grid", "maximum XOR" | [Search with a trie](#ti-search) |

@trick Name the simple option first
"A sorted list with bisect finds all words with a beginning in O(log n). If words are added all the time, or each node should store something, I use a trie." This shows that you choose with a reason.
@end

## Three tests for every solution
1. One word is the beginning of another: `app` and `apple`.
2. A text that leaves the trie in the middle.
3. An empty trie, and an empty text.
