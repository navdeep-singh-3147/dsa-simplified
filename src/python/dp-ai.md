title: Dynamic programming in ML
lead: Speech recognition, tagging and evaluation use the same small tables. Two of them are worth writing yourself.
---
## Viterbi: the most likely hidden story
You cannot see whether a patient is well or ill. You only see how they feel: ok, cold, dizzy. Which list of hidden states explains the observations best?

The number of possible lists is huge. But two lists that end in the **same state** have the same future. So keep only the better one. This is the whole idea.

@ladder viterbi

@dry viterbi

@trick Two ways into one place: forget the worse one
This sentence is the reason why dynamic programming works. Dijkstra, Viterbi and edit distance all use it.
@end

With logarithms, and as NumPy arrays, one step is a single line. This is what real code looks like:

```python run Viterbi with NumPy and logarithms
import numpy as np

def viterbi(seen, start, move, show):
    """start: (k,)   move: (k, k)   show: (k, number of symbols)   seen: list of symbol numbers"""
    start, move, show = np.log(start), np.log(move), np.log(show)
    best = start + show[:, seen[0]]
    back = []
    for x in seen[1:]:
        scores = best[:, None] + move            # from every old state to every new one
        back.append(scores.argmax(axis=0))       # where the best way came from
        best = scores.max(axis=0) + show[:, x]
    way = [int(best.argmax())]
    for b in reversed(back):                     # walk back
        way.append(int(b[way[-1]]))
    return way[::-1]

print(viterbi([0, 1, 2], [0.6, 0.4], [[0.7, 0.3], [0.4, 0.6]], [[0.5, 0.4, 0.1], [0.1, 0.3, 0.6]]))
```

0 is "well" and 1 is "ill". In place of storing whole ways, it stores only where each state came from. That saves a lot of memory.

## Word error rate
How good is a speech recognition system? Compare its text with the correct one: edit distance on **words**, divided by the number of correct words.

```python run Word error rate (WER)
def wer(right, heard):
    a, b = right.lower().split(), heard.lower().split()
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        diagonal, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            diagonal, row[j] = row[j], diagonal if x == y else 1 + min(row[j], row[j - 1], diagonal)
    return row[-1] / len(a)

print(wer("turn on the light", "turn off the light please"))
```

Two changes for four words: 0.5. The value can be larger than 1 if the system writes many extra words.

## ROUGE-L: compare a summary
The longest common subsequence of words, seen from both sides: how much of the reference is covered, and how much of the answer is useful.

```python run ROUGE-L in a few lines
def rouge_l(reference, answer):
    a, b = reference.split(), answer.split()
    t = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a, 1):
        for j, y in enumerate(b, 1):
            t[i][j] = t[i - 1][j - 1] + 1 if x == y else max(t[i - 1][j], t[i][j - 1])
    common = t[-1][-1]
    recall, precision = common / len(a), common / len(b)
    return round(2 * precision * recall / (precision + recall), 3) if common else 0.0

print(rouge_l("the cat sat on the mat", "the cat lay on a mat"))
```

@say Name the weak point
"Both scores compare only words. A correct answer in other words gets a low score. So for LLM answers I add a check by meaning, with embeddings or with a second model as a judge."
@end

## Common mistakes
- **Multiplying many probabilities.** They become 0. Add logarithms.
- **The best state for each observation alone.** It ignores the moves between states.
- **Dividing the WER by the wrong length.** It is the number of words in the **correct** text.

## Where to go next
How to compare two systems, and when to trust a model as judge: [Evaluate an AI system](#pt-eval).

## Practise
{{viterbi}} {{edit_distance}} {{lcs}}
