title: Tries in language models
lead: Each step is a token in place of a letter. This is how you force a model to give one of the allowed answers.
---
## The idea
You ask a model for the city of an order. It must be one of 5,000 known cities. If you only ask nicely, it will invent one sooner or later. With a trie of tokens, the model can **only** walk along existing paths.

```text The allowed answers as a trie of tokens
top
 ├─ "New"
 │    ├─ " York"  ── end
 │    └─ " Delhi" ── end
 └─ "Paris" ── end
```

## Worked example: which tokens may come next?
@ladder allowed_tokens

@dry allowed_tokens

## Use it while generating
```python run The best allowed token in each step
def build(options):
    root = {}
    for o in options:
        node = root
        for t in o + ["<end>"]:
            node = node.setdefault(t, {})
    return root

def generate(scores_for, options):
    """scores_for(tokens) returns a score for every token, like a model."""
    node, out = build(options), []
    while True:
        scores = scores_for(out)
        token = max(node, key=lambda t: scores.get(t, float("-inf")))    # only children
        if token == "<end>":
            return out
        out.append(token)
        node = node[token]                       # one step down, no new walk

def toy_model(tokens):                           # it would love to say "London"
    return {"London": 9.0, "New": 3.0, "Paris": 2.5, " Delhi": 1.0, " York": 0.4, "<end>": 0.1}

print(generate(toy_model, [["New", " York"], ["New", " Delhi"], ["Paris"]]))
```

"London" has the highest score, but it is not a child of the top node. So it can never be chosen.

@trick Keep the node, not the prefix
During generation, remember the current node. Then each step is O(1), and you never walk from the top again.
@end

## A tokenizer with a trie
Some tokenizers always take the **longest** known piece. With a trie, one walk finds it: remember the last mark that you passed.

```python run Longest match first
def build(vocab):
    root = {}
    for piece in vocab:
        node = root
        for c in piece:
            node = node.setdefault(c, {})
        node["$"] = piece
    return root

def tokenize(root, text):
    out, i = [], 0
    while i < len(text):
        node, j, best = root, i, None
        while j < len(text) and text[j] in node:
            node = node[text[j]]
            j += 1
            best = node.get("$", best)           # the longest piece so far
        out.append(best or text[i])              # unknown: take one character
        i += len(out[-1])
    return out

print(tokenize(build(["un", "happy", "happiness", "ness", "h"]), "unhappiness"))
```

Learned tokenizers such as BPE do not use the longest match. They apply learned [merges in order](#text-ai).

@say Greedy or constrained beam search?
"Taking the best allowed token in each step can lead into a bad branch. So for short fixed lists, I would also score every complete answer and take the best one. For large lists I combine the trie with beam search."
@end

## Common mistakes
- **Tokenizing answers without the space.** " York" and "York" are different tokens.
- **Forgetting the end token** when one answer is the beginning of another.
- **Filtering after the choice.** Then you must try again. Filter the scores before it.

## Practise
{{allowed_tokens}} {{wordpiece}} {{bpe_merges}}
