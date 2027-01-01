title: Compare two texts
lead: A table with one text at the side and the other one at the top. Each cell asks the same question for two beginnings.
---
## The idea
You want to compare two long letters. Take only the first few words of each, compare those, and then add one word at a time. Each cell of the table holds the answer for "the first i of a" and "the first j of b".

```text What the three neighbours mean for a cell
diagonal   both texts without their last letter
above      a without its last letter       (delete)
left       b without its last letter       (insert)
```

## Worked example 1: what do they have in common?
@ladder lcs

@dry lcs

@trick The extra row and column
Row 0 and column 0 stand for the empty text. So the table has m + 1 rows, and the letter that belongs to row i is `a[i - 1]`.
@end

## Worked example 2: how many changes?
@ladder edit_distance

@dry edit_distance

## Get the way, not only the number
Walk back from the last cell. At each step, ask which neighbour gave the value.

```python run Which words are equal? A small diff
def diff(a, b):
    t = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            t[i][j] = t[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(t[i - 1][j], t[i][j - 1])
    out, i, j = [], len(a), len(b)
    while i or j:
        if i and j and a[i - 1] == b[j - 1]:
            out.append("  " + a[i - 1]); i -= 1; j -= 1
        elif j and (not i or t[i][j - 1] >= t[i - 1][j]):
            out.append("+ " + b[j - 1]); j -= 1
        else:
            out.append("- " + a[i - 1]); i -= 1
    return out[::-1]

print("\n".join(diff("the cat sat".split(), "the dog sat down".split())))
```

## Less space
For the number alone, you need only the last row. That is O(n) in place of O(m · n).

```python run Edit distance with one row
def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        diagonal, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            diagonal, row[j] = row[j], diagonal if x == y else 1 + min(row[j], row[j - 1], diagonal)
    return row[-1]

print(distance("horse", "ros"), distance("kitten", "sitting"))
```

@trick Offer it, do not start with it
Write the full table first. It is easier to explain and to check. Then say: "I only read the last row, so I can reduce the space to O(n)."
@end

## Worked example 3: in how many ways?
@ladder distinct_subseq

@dry distinct_subseq

## Worked example 4: a pattern with a star
@ladder regex_match

@dry regex_match

@trick Recursion first, then a memory
For hard rules, write the recursion with two places (i, j). Each rule is one line. Then `@cache` gives O(m · n). The table is only the last step, and often nobody asks for it.
@end

## Worked example 5: mix two texts
@ladder interleave

@dry interleave

## Common substring: no gaps
"Substring" means neighbours. Then the count starts again at 0 when two letters differ, and the answer is the largest cell, not the last one.

```python run Longest common substring
def common(a, b):
    row, best, end = [0] * (len(b) + 1), 0, 0
    for i, x in enumerate(a, 1):
        new = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            if x == y:
                new[j] = row[j - 1] + 1          # one longer than the diagonal
                if new[j] > best:
                    best, end = new[j], i
        row = new
    return a[end - best:end]

print(common("transformer", "information"))
```

## More problems with the same table
| Problem | If equal | If different |
|---|---|---|
| Longest common subsequence | 1 + diagonal | max(above, left) |
| Edit distance | diagonal | 1 + min(all three) |
| Longest common **substring** | 1 + diagonal | 0, and keep the largest cell |
| Longest palindrome by removing letters | LCS of the text and its reverse | |
| Is b hidden in a, how many times? | diagonal + above | above |

## Common mistakes
- **`a[i]` in place of `a[i - 1]`.**
- **Subsequence or substring?** Ask. A substring has no gaps.
- **Wrong borders** in the edit distance: row 0 is 0, 1, 2, 3 and not all 0.

## Practise
{{lcs}} {{edit_distance}} {{distinct_subseq}} {{regex_match}} {{interleave}}
