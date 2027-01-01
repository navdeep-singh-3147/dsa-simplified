title: Beam search and sampling
lead: How a language model chooses its next words is a heap problem. Interviewers for AI roles like it, because it joins an algorithm with your daily work.
---
## The idea
A model gives a probability for each possible next token. How do you choose?

| Method | How it chooses | Good for | Weak point |
|---|---|---|---|
| Greedy | Always the best token | Short, fixed answers | Cannot go back: a good start can lead to a bad end |
| Beam search | Keeps the k best sequences | Translation, speech to text | k times the work, texts become dull |
| Top-k sampling | A random one of the k best | Chat, stories | k is the same when the model is sure and when it is not |
| Top-p sampling | A random one of the smallest group that reaches p | Chat, stories | Needs a sort |

## Worked example: beam search
@ladder beam_search

@dry beam_search

@trick Add logarithms
0.1 multiplied 400 times is 0 for a computer. The logarithm of a product is the sum of the logarithms, so the order of the sequences stays the same and nothing gets lost.
@end

## Top-k and top-p sampling
```python run Choose from the best tokens
import heapq
import random

def top_k(probs, k, rng):
    best = heapq.nlargest(k, probs.items(), key=lambda t: t[1])
    tokens, weights = zip(*best)
    return rng.choices(tokens, weights)[0]          # the weights need no sum of 1

def top_p(probs, p, rng):
    total, kept = 0, []
    for token, q in sorted(probs.items(), key=lambda t: -t[1]):
        kept.append((token, q))
        total += q
        if total >= p:                              # the token that reaches p is included
            break
    tokens, weights = zip(*kept)
    return rng.choices(tokens, weights)[0], tokens

probs = {"cat": 0.5, "dog": 0.3, "fish": 0.15, "car": 0.05}
rng = random.Random(0)
print([top_k(probs, 2, rng) for _ in range(6)])
print(top_p(probs, 0.9, rng)[1])
```

Top-k is O(V log k) with a heap. Top-p needs the order of all tokens, so it is O(V log V).

@say What you add in an interview
"In a real system I handle three more things. A beam that produced the end token is finished and moves to a separate list. I divide the score by a power of the length, because long texts have smaller sums. And I run all beams as one batch on the GPU, because the heap is cheap and the model call is not."
@end

## Common mistakes
- **Multiplying probabilities.** Long sequences all become 0.
- **Comparing beams with different lengths** without a correction.
- **Copying long token lists** in each step. Store the last token and a pointer to the beam before.

## Where to go next
The settings temperature, top-k and top-p as one function, and the whole generation loop: [Choose the next token](#lm-generate).

## Practise
{{beam_search}} {{top_k_docs}}
