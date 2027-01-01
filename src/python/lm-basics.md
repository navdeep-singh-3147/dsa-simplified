title: The parts of a language model
lead: A transformer is a short program. Learn its six parts and their shapes, and you can write each of them in an interview.
---
## The idea
A group sits around a table and continues a story, one word at a time. Before the next word, everybody looks back at what was said (attention), then thinks alone for a moment (the small network). This happens in several rounds. At the end, they vote for the next word.

@flow The way of a text through the model
col: t | Tokens | (T,) | b | The text as a list of numbers.
col: e | Vectors | (T, D) | b | Each token becomes a vector from a table. Its position is added here or inside the attention.
col: a | Attention | (T, D) | a | Each token collects information from the tokens before it.
col: f | Small network | (T, D) | a | Each token is processed alone: wider, a bend, and back to D.
col: s | Scores | (T, V) | g | Each vector is compared with the vector of every token in the vocabulary.
edge: t>e, e>a, a>f, f>s
@end

Read the picture from left to right. The text becomes token numbers, and each number becomes a vector with D values. Attention mixes information between the tokens. The small network then works on each token alone. Attention and network together are one **block**, and a model repeats it many times. At the end, each vector is turned into one score for every token of the vocabulary.

## The six parts
| Part | You write | Page |
|---|---|---|
| Attention with a mask | `softmax(q @ k.T / sqrt(d)) @ v` | [Attention](#lm-attention) |
| Several heads | Split, attend, join | [Heads](#lm-heads) |
| Positions | Turn `q` and `k` | [Positions](#lm-position) |
| Normalization and way around | `x + f(norm(x))` | [Layers](#nn-layers) |
| Loss | Predict the **next** token | [Training](#lm-train) |
| Generation | Cache, temperature, top-p | [Cache](#lm-cache), [generation](#lm-generate) |

@trick Four letters for every shape
B is the batch, T the number of tokens, D the size of a vector, V the vocabulary. Write them next to each line. Interviewers use the same letters.
@end

## How many weights does it have?
This is a common quick question. Count the matrices.

```python run Count the weights of a GPT-2 style model
def count(vocab, length, d, layers):
    embed = vocab * d + length * d
    attention = 4 * (d * d + d)              # q, k, v, out, each with a bias
    network = (d * 4 * d + 4 * d) + (4 * d * d + d)
    norms = 2 * 2 * d
    return embed + layers * (attention + network + norms) + 2 * d

n = count(vocab=50257, length=1024, d=768, layers=12)
print(f"{n:,}")                              # GPT-2 small has 124 million
```

**Short form:** about `12 · D²` for each layer, plus `V · D`. For D = 768 and 12 layers: 12 · 12 · 590,000 = 85 million, plus 39 million for the vocabulary.

## The smallest language model
Before transformers, there were counts: which letter follows which? This warm-up is asked too, because it has all parts of a language model: probabilities, sampling and a loss.

```python run A model that only knows the last letter
import numpy as np
names = ["anna", "hannah", "nina", "ina", "dana", "diana", "hana"]
chars = sorted(set("".join(names))) + ["."]                       # "." is start and end
at = {c: i for i, c in enumerate(chars)}
count = np.ones((len(chars), len(chars)))                         # + 1 for everything
for n in names:
    for a, b in zip("." + n, n + "."):
        count[at[a], at[b]] += 1
p = count / count.sum(axis=1, keepdims=True)                      # each row: what comes next?

rng = np.random.default_rng(3)
for _ in range(4):
    out, c = "", "."
    while len(out) < 9:
        c = chars[rng.choice(len(chars), p=p[at[c]])]
        if c == ".":
            break
        out += c
    print(out, end="  ")
loss = np.mean([-np.log(p[at[a], at[b]]) for n in names for a, b in zip("." + n, n + ".")])
print("\nloss", round(loss, 3), " knowing nothing:", round(np.log(len(chars)), 3))
```

A transformer does the same, but it looks at all letters before and not only at the last one.

## How to prepare
@steps
1. Write [causal attention](#lm-attention) until you can do it in ten minutes without help.
2. Add [heads](#lm-heads), then a [cache](#lm-cache). Many rounds follow exactly this order.
3. Do the [broken transformer](#lm-debug) with a timer: 40 minutes.
4. Write everything once in PyTorch. The names change, the shapes do not.
@end

## Practise
{{causal_attention}} {{multi_head}} {{kv_cache}} {{fix_transformer}}
