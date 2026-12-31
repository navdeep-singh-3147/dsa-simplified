title: Text code for AI roles
lead: Small text tools that you use every day around language models, and that interviewers like to ask: a tokenizer, a stop word in a stream, and a score for overlapping text.
---
## Why this page exists
In AI interviews, string questions often come in another form: "Write a tiny tokenizer" or "Cut the answer at the stop text". They need no deep algorithm. They test whether your loops are clean and whether you think of the ugly inputs.

| Task | What it tests |
|---|---|
| Learn BPE merges | Counting pairs, joining from left to right |
| Split a word with a vocabulary | Longest piece first, the case "nothing fits" |
| Stop text in a stream | State between chunks |
| Overlap of two texts | Counts and sets, division by zero |

## Worked example 1: learn a tokenizer
**Task.** Byte pair encoding starts with single characters. It joins the most frequent pair of neighbours, again and again.

Why not use whole words? There are too many, and a new word would be unknown. Why not single letters? Then the texts become very long. BPE finds the middle: frequent parts become one token, rare words are built from parts.

@ladder bpe_merges

@dry bpe_merges

@trick Neighbour pairs in one line
`zip(tokens, tokens[1:])` gives all pairs of neighbours. With `Counter(zip(tokens, tokens[1:]))` you count them. The same line counts pairs of words.
@end

**What real tokenizers add:** they work on bytes, so every text is possible. They count each different word once with its frequency. And they store the **order** of the merges, because a new text must be joined in the same order.

## Worked example 2: use a vocabulary
**Task.** Split a word into the longest known pieces, as BERT does.

@ladder wordpiece

@dry wordpiece

@trick for with else
The `else` after a `for` loop runs only when no `break` happened. It is the shortest way to say "nothing was found". Explain it aloud, because many people do not know it.
@end

## Worked example 3: stop text in a stream
**Task.** Show the answer of a model chunk by chunk, but stop at a certain text and never show a part of it.

@ladder stop_stream

@dry stop_stream

@trick Hold back the end that could be a beginning
When a text arrives in pieces, something you search for can be cut in two. So keep the last `len(stop) - 1` characters or fewer, and put them in front of the next chunk. This also works for searching a word in a file that you read in blocks.
@end

## Overlap of two texts
How similar are an answer and the correct answer? A simple score counts the words that both have. F1 joins precision and recall. The question answering benchmark SQuAD uses it.

```python run F1 on words
from collections import Counter

def f1(answer, truth):
    a, t = answer.lower().split(), truth.lower().split()
    if not a or not t:
        return float(a == t)                       # both empty: 1.0
    same = sum((Counter(a) & Counter(t)).values()) # each word at most as often as in both
    if same == 0:
        return 0.0
    precision, recall = same / len(a), same / len(t)
    return round(2 * precision * recall / (precision + recall), 3)

print(f1("the cat sat", "the cat sat down"), f1("a dog", "the cat"), f1("", ""))
```

`&` on two Counters takes the smaller count of each word. So repeating a word does not raise the score.

## Pairs and triples of words
An **n-gram** is a group of n words that follow each other. N-grams are used to measure overlap and to find near-duplicates in training data.

```python run Near-duplicate documents
def ngrams(text, n):
    words = text.lower().split()
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}

def jaccard(a, b, n=2):
    x, y = ngrams(a, n), ngrams(b, n)
    return round(len(x & y) / len(x | y), 2) if x | y else 0.0

print(jaccard("the model answers the question", "the model answers a question"))
print(jaccard("one two three", "four five six"))
```

**Jaccard similarity** is the number of shared items divided by the number of all different items. Comparing all pairs of a million documents is O(n²). In practice, MinHash finds likely pairs first.

## Cut a text without breaking words
```python run Shorten to a limit
def shorten(text, limit):
    if len(text) <= limit:
        return text
    cut = text.rfind(" ", 0, limit + 1)            # last space inside the limit
    return text[:cut if cut > 0 else limit].rstrip()

print(shorten("retrieval finds the right documents", 20))
print(shorten("supercalifragilistic", 5))
```

A limit in **characters** is not a limit in tokens. For a model, count tokens with its own tokenizer.

## Common mistakes
- **Forgetting the rest at the end of a stream.** What you held back is normal text if the stop never came.
- **Dividing by zero.** An empty answer has no words.
- **Joining pairs that overlap.** In "aaa" the pair "aa" can be joined only once.
- **Lowercase after tokenizing.** Clean first, then split, in the same way for both texts.

## Practise
{{bpe_merges}} {{wordpiece}} {{stop_stream}} More tasks of this kind are on [Build small AI tools](#practical).
