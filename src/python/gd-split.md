title: Cut and group
lead: Cut a text or a row into parts. Find out how far a part must go at least, and cut as early as you can.
---
## The idea
You pack books into boxes, and all books of one author must be in the same box. You take a book by Smith. So the box cannot be closed before the **last** Smith. If another author is in the box as well, perhaps you must wait even longer. When nobody in the box has another book outside, close it.

## Worked example 1: every letter in one part
@ladder partition_labels

@dry partition_labels

@trick First pass: where is the last one?
`last = {c: i for i, c in enumerate(s)}` is one line, because later values overwrite earlier ones. Then one walk with a moving end is enough.
@end

## Worked example 2: groups of cards
@ladder straights

@dry straights

@trick The smallest has no choice
It can only be the first card of a group. So decide for it, and everything else in this group is fixed. Ask in every grouping problem: who has no choice?
@end

## Worked example 3: two neighbours, two passes
@ladder candy

@dry candy

@trick Split a rule with two sides
"More than both neighbours" is hard. "More than the left one" is one pass. "More than the right one" is another pass. Take the maximum of both.
@end

## As few parts as possible
Sometimes you want **few** parts, with a limit for each. Then fill each part as much as you can.

```python run Lines of a text with at most `width` letters
def wrap(words, width):
    lines, line = [], ""
    for w in words:
        if line and len(line) + 1 + len(w) > width:
            lines.append(line)               # it does not fit any more: start a new line
            line = w
        else:
            line = (line + " " + w).strip()
    return lines + [line] if line else lines

print(wrap("the quick brown fox jumps over the dog".split(), 11))
```

If you search the smallest possible limit for k parts, combine it with [binary search on the answer](#search-answer).

## Common mistakes
- **Cutting at the first place where the letter changes.** The letter can come back later.
- **Starting with the largest card or any card.** Only the smallest (or the largest) has no choice.
- **One pass for both neighbours.** The right neighbour is not decided yet.

## Practise
{{partition_labels}} {{straights}} {{candy}} {{split_largest}}
