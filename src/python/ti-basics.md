title: How tries work
lead: A tree of letters. Words with the same beginning share the same path, so questions about beginnings become a short walk.
---
## The idea
Look up a word in a printed dictionary: you go to C, then to CA, then to CAT. You never read the words that begin with other letters. A trie (say "try") does exactly this.

@pic trie-words

- Each **step down** is one letter.
- Each **path** from the top is a beginning of a word.
- A **mark** says that a word ends here.

## In Python: dicts inside dicts
```python run Build one and look inside
def insert(root, word):
    node = root
    for c in word:
        node = node.setdefault(c, {})       # go there, make it if it is missing
    node["$"] = True                        # a word ends here

root = {}
for w in ["to", "ten", "tea"]:
    insert(root, w)
print(root)
print("$" in root["t"]["o"], "$" in root["t"])
```

`setdefault(c, {})` returns the child if it exists. If not, it stores an empty dict and returns it. So one line covers both cases.

@trick Dict and mark in place of a class
LeetCode solutions often write a `TrieNode` class with `children` and `is_end`. A nested dict with the key `"$"` does the same with half of the code. Say what the key means.
@end

## Trie, set or sorted list?
| Question | Set | Sorted list | Trie |
|---|---|---|---|
| Is this exact word there? | O(m) | O(m log n) | O(m) |
| Does any word begin with this? | no, or O(n · m) | O(m log n) | O(m) |
| All words with this beginning | O(n · m) | fast, they stand together | fast, they are below one node |
| Patterns such as `b.d` | O(n · m) | O(n · m) | only the fitting paths |
| Add a word | O(m) | O(n) | O(m) |
| Memory | small | smallest | largest: a dict for each letter |

`m` is the length of the word, `n` the number of words.

@trick Do not use a trie for exact words
For "is this word in the list?", a set is faster and smaller. Use a trie when **beginnings** matter.
@end

## Worked example: write the class
@ladder trie_class

@dry trie_class

In the dry run, a tinted node has the mark: a word ends there. The blue node is the one where you stand.

## Go deeper: delete a word, and count
To delete a word, remove its mark. Then remove the nodes that nobody needs any more, from the back. With a counter in each node, "how many words begin with this?" is one walk.

```python run A trie that counts
class Trie:
    def __init__(self):
        self.root = {"n": 0}

    def add(self, word, d=1):                    # d = -1 removes the word
        node = self.root
        for c in word:
            node = node.setdefault(c, {"n": 0})
            node["n"] += d                       # words that pass this node
        node["end"] = node.get("end", 0) + d

    def count(self, start):
        node = self.root
        for c in start:
            node = node.get(c)
            if not node:
                return 0
        return node["n"]

t = Trie()
for w in ("car", "cat", "dog"):
    t.add(w)
print(t.count("ca"), t.count("d"), t.count("x"))
t.add("cat", -1)
print(t.count("ca"))
```

(The keys `"n"` and `"end"` are safe only if they cannot be letters here: use a class with fields for real data.)

## Common mistakes
- **No mark.** Then every beginning counts as a word.
- **`node[c] = {}` without a check.** It throws away everything below.
- **Not starting at the top** for each new word.

## Practise
{{trie_class}}
