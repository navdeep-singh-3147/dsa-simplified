title: All stock problems
lead: Six well-known questions with one picture. Draw the states, write one line for each state, and change only what the rule changes.
---
## The idea
On each evening you are in one of two situations: you **hold** a share, or you are **free**. Keep the best money for each. There are only two arrows: buy (free → hold) and sell (hold → free).

@graph Two states, two arrows. You can also stay where you are
node free 60 60
node hold 260 60
edge free hold buy ->
edge hold free sell ->
@end

```python The frame
hold, free = float("-inf"), 0
for p in prices:
    hold, free = max(hold, free - p), max(free, hold + p)
return free
```

`hold` starts at minus infinity, because you cannot hold a share before the first day.

@trick Write all states in one line
`hold, free = ..., ...` uses the old values on the right side. With two separate lines, the second one would already see the new value.
@end

## Six rules, six small changes
| Rule | What changes | Link |
|---|---|---|
| Only **one** sale | Buy from 0 and not from `free`: `hold = max(hold, -p)` | [Running best](#kadane) |
| As many as you like | Nothing | below |
| A **fee** for each sale | `free = max(free, hold + p - fee)` | below |
| One day **pause** after a sale | A third state `sold` | [States](#dp-seq) |
| At most **two** sales | Two pairs of states | below |
| At most **k** sales | k pairs | below |

```python run Three of them
def many(prices):
    hold, free = float("-inf"), 0
    for p in prices:
        hold, free = max(hold, free - p), max(free, hold + p)
    return free

def with_fee(prices, fee):
    hold, free = float("-inf"), 0
    for p in prices:
        hold, free = max(hold, free - p), max(free, hold + p - fee)
    return free

def one(prices):
    hold, free = float("-inf"), 0
    for p in prices:
        hold, free = max(hold, -p), max(free, hold + p)
    return free

print(one([7, 1, 5, 3, 6, 4]), many([7, 1, 5, 3, 6, 4]), with_fee([1, 3, 2, 8, 4, 9], 2))
```

### As many sales as you like: a shorter way
Every rise between two days can be taken. So add all positive differences. This is [greedy](#gd-basics), and here it is right, because a long rise is the sum of its daily rises.

```python run Add every rise
def many(prices):
    return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))

print(many([7, 1, 5, 3, 6, 4]))
```

## Worked example: at most k sales
@ladder stock_k

@dry stock_k

@trick The special case for a large k
n days allow at most n / 2 sales. If k is larger, there is no limit, and you add every rise. Interviewers test with k = 1,000,000,000.
@end

@say When you get any stock question
"I draw the states first: hold and free. Your rule says at most two sales, so I need two pairs. Each state is one line." Then the code is four lines, and you can answer every change of the rule.
@end

## Where you meet states again
- A task queue: waiting, running, failed, done.
- [Viterbi](#dp-ai): hidden states and the most likely way through them.
- A text parser: inside or outside of quotes.

## Common mistakes
- **`hold = 0` at the start.** Then you sell a share that you never bought.
- **Selling before buying** in the order of the lines, when you allow both on one day. For these rules it does not matter, for the pause it does.
- **Counting a sale twice:** once for buying and once for selling.

## Practise
{{max_profit}} {{stock_cooldown}} {{stock_k}}
