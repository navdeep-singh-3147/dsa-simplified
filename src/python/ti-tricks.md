title: All trie tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Trie class](#ti-basics) | Dicts inside dicts, `"$"` marks the end of a word | O(m) each |
| [Shortest match](#ti-prefix) | Walk down, return at the first mark | O(m) |
| [Longest match](#ti-ai) | Walk down, remember the last mark | O(m) |
| [Suggestions](#ti-prefix) | Each node stores its first results | O(1) for each key |
| [Unknown letter](#ti-search) | At a dot, try all children | O(26ᵐ) worst case |
| [Allowed tokens](#ti-ai) | The children of the current node | O(1) for each step |

## Every trick
@@TRICKS Tries@@

## Code to write without thinking
```python Lines that save time
node = node.setdefault(c, {})             # one step down, make it if missing
node["$"] = word                          # a word ends here
if c not in node: return False            # left the trie
return "$" in node                        # a word, not only a beginning
any(fits(node[k], i + 1) for k in node if k != "$")
```

## Before you say "done"
1. Is the mark set and checked?
2. Does each word start at the top?
3. Did you say why a set is not enough here?
4. Did you name the memory: one node for each letter in the worst case?
