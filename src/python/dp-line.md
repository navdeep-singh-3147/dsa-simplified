title: One line
lead: The answer for the first i items is built from the answers for fewer items. Mostly you look back one or two places.
---
## The idea
You walk along a street and keep a note: "the best I can have up to this house". At each new house you need only your last notes, not the whole way.

```python The template
best = [START] * (n + 1)
for i in range(1, n + 1):
    best[i] = JOIN(best[i - 1], best[i - 2], ..., item[i - 1])
return best[n]
```

`best[i]` stands for the **first i items**. So item number i is at index `i - 1`. This shift by one costs many people the interview. Write it down.

## Worked example 1: take it or leave it
@ladder house_robber

@dry house_robber

@trick Two variables in place of a table
If you only look back one or two places, keep only those values. `a, b = b, new` moves both in one line.
@end

**Houses in a circle:** the first and the last one are neighbours. Solve it twice, without the first and without the last house: `max(rob(a[1:]), rob(a[:-1]))`. Handle a single house separately.

## Worked example 2: split a text into words
@ladder word_break

@dry word_break

@trick Only useful lengths
Look back at most as far as the longest word. For a text with 10,000 letters and words up to 10 letters, that is 1,000 times less work.
@end

## Worked example 3: count with conditions
@ladder decode_ways

@dry decode_ways

## Worked example 4: a circle
@ladder rob_circle

@dry rob_circle

@trick Break the circle
One of the two neighbours at the joint is not taken. So solve two lines, one without the first and one without the last, and take the better one.
@end

## Worked example 5: which ticket was the last one?
@ladder ticket_cost

@dry ticket_cost

## Go deeper: the smallest number of parts
Word Break asks "is it possible?". With `min` in place of `or` you get the smallest number of parts. This is how a tokenizer with the fewest pieces works. Give each piece a cost, and you get the split of a unigram tokenizer such as SentencePiece.

```python run The split with the lowest cost
def split(text, cost):
    """cost[piece]: minus the logarithm of its probability. Lower is better."""
    best = [(0.0, [])] + [(float("inf"), None)] * len(text)
    for j in range(1, len(text) + 1):
        for i in range(j):
            piece = text[i:j]
            if piece in cost and best[i][0] + cost[piece] < best[j][0]:
                best[j] = (best[i][0] + cost[piece], best[i][1] + [piece])
    return best[-1]

print(split("unhappy", {"un": 2.0, "happy": 3.0, "unh": 6.0, "appy": 6.0, "u": 4.0, "n": 4.0}))
```

## Common mistakes
- **Mixing up** "first i items" and "item i".
- **Forgetting `best[0]`.** The empty start is almost always needed.
- **Greedy for splitting.** The longest word first can lead to a dead end.

## Practise
{{house_robber}} {{rob_circle}} {{word_break}} {{decode_ways}} {{ticket_cost}}
