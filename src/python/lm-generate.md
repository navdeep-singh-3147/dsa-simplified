title: Choose the next token
lead: The model only gives scores. How you choose from them decides whether the text is boring, good or nonsense.
---
## The idea
You ask a friend to continue "The weather today is ...". She has a list of ideas in her head: "nice" 50 %, "bad" 30 %, "strange" 15 %, "purple" 5 %. She can always say the best one, or roll a dice. If she rolls it, "purple" will come sometimes. So first remove the strange ideas, then roll.

| Setting | What it does | Value for facts | Value for stories |
|---|---|---|---|
| Temperature | Below 1 sharpens, above 1 flattens | 0 to 0.3 | 0.8 to 1.0 |
| Top-k | Only the k best tokens | small | 40 to 100 |
| Top-p | The smallest group that reaches p | 0.9 | 0.9 to 0.95 |
| Min-p | Only tokens with at least a part of the best probability | 0.1 | 0.05 |

## Worked example
@ladder sampling_probs

@dry sampling_probs

@trick Remove by minus infinity, and only one softmax at the end
Every rule (top-k, top-p, forbidden words, [allowed tokens](#ti-ai)) sets scores to minus infinity. So you can combine them in any number, and the probabilities always add up to 1.
@end

@trick The sum before the token decides
Top-p keeps a token if the sum **before** it is below p. Then the token that crosses the limit is kept, and there is always at least one.
@end

## The generation loop
```python run Generate with any model
import numpy as np

def generate(model, tokens, limit, stop, rng, temperature=1.0):
    """model(tokens) returns the scores for the next token."""
    tokens = list(tokens)
    for _ in range(limit):
        s = model(tokens) / temperature
        p = np.exp(s - s.max())
        t = int(rng.choice(len(p), p=p / p.sum()))
        if t == stop:
            break
        tokens.append(t)
    return tokens

words = ["the", "cat", "sat", "down", "<end>"]
follow = np.array([[0, 5, 1, 0, 0], [0, 0, 5, 1, 1], [0, 0, 0, 5, 2], [0, 0, 0, 0, 6], [0, 0, 0, 0, 0.]])
out = generate(lambda t: follow[t[-1]], [0], 10, 4, np.random.default_rng(1))
print(" ".join(words[t] for t in out))
```

## Draw from probabilities without rng.choice
A popular small question. Add up the probabilities, throw a random number between 0 and 1, and look where it falls. That is [binary search](#bisect).

```python run Cumulative sum and searchsorted
import numpy as np
p = np.array([0.5, 0.3, 0.2])
rng = np.random.default_rng(0)
draws = np.searchsorted(np.cumsum(p), rng.random(100000), side="right")
print(np.bincount(draws) / 100000)
```

**Another way:** add a random number of the Gumbel kind to each score and take the largest. This gives exactly the same probabilities, and it needs no softmax.

```python run The Gumbel trick
import numpy as np
rng = np.random.default_rng(0)
scores = np.log(np.array([0.5, 0.3, 0.2])) + 7                  # any constant is fine
noise = -np.log(-np.log(rng.random((100000, 3))))
print(np.bincount((scores + noise).argmax(1)) / 100000)
```

## Less repetition
A model likes to repeat itself. A **penalty** lowers the scores of tokens that already appeared.

```python run Repetition penalty
import numpy as np

def penalize(scores, used, strength=1.3):
    s = scores.copy()
    for t in set(used):
        s[t] = s[t] / strength if s[t] > 0 else s[t] * strength        # both make it less likely
    return s

print(penalize(np.array([2.0, -1.0, 1.0]), [0, 0, 1]).round(2))
```

@trick Negative scores need the opposite operation
Dividing −1 by 1.3 gives −0.77, which is **more** likely. So multiply negative scores. Interviewers look for this line.
@end

[Beam search](#hp-beam) keeps several texts at the same time, in place of drawing one.

@say "Temperature 0 still gives different answers. Why?"
"On a GPU, additions in a different order give slightly different results, and the batch changes the order. If two tokens have almost the same score, another one wins, and from there the text is different. Some models also share work between the texts of a batch."
@end

## Common mistakes
- **Temperature 0** without a special case: division by zero.
- **Top-p without sorting.**
- **Returning the sorted probabilities** and not putting them back into the order of the tokens.
- **Top-k larger than the vocabulary.**

## Practise
{{sampling_probs}} {{beam_search}} {{allowed_tokens}} {{stop_stream}}
