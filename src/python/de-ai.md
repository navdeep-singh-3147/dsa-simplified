title: Design for AI systems
lead: The same building blocks with a new kind of key: a vector. Questions like these come up more and more in interviews for GenAI roles.
---
## A cache that understands meaning
A call to a language model is slow and costs money. Many users ask the same thing: "What is the capital of France?" and "France capital?". A normal cache sees two different texts. A **semantic cache** compares the meaning: two vectors that point in almost the same direction.

Follow the picture from left to right. The question becomes a vector, and the cache looks for the most similar stored one. If it is similar enough, the old answer is used. If not, the model is asked, and the new answer is stored.

@flow The way of a question through a semantic cache
col: q | Question | as text | b | The text that the user typed.
col: v | Vector | length 1 | b | An embedding model turns the text into numbers. They are scaled to the length 1.
col: c | Most similar one | dot products | a | The cache compares the vector with every stored one and takes the best.
col: h | Stored answer | fast, no cost | g | The similarity reaches the limit. The old answer is returned. ;; m | Language model | slow, costs money | a | No stored question is similar enough. The model answers, and the cache stores vector and answer.
edge: q>v, v>c, c>h:similar, c>m:not similar
@end

@ladder semantic_cache

@dry semantic_cache

@trick Scale once, compare often
If all vectors have the length 1, the cosine similarity is just a dot product. Do the division when you store, not at every question.
@end

@say The questions that come next
"How do you choose the limit?" With real pairs of questions: count wrong hits and missed hits for several limits. "What can go wrong?" Opposite questions can be very similar, and answers become old. So I add a time limit, and I never share answers that depend on the user. "And a million entries?" A vector index in place of the loop.
@end

## Keep a conversation within the limit
**Task.** A chat has a maximum number of tokens. Keep the system message and as many of the **newest** messages as fit.

```python run Cut a conversation to fit
def fit(messages, limit, count=lambda m: len(m["text"].split())):
    """messages[0] is the system message. Keeps it and the newest ones that fit."""
    system, rest = messages[0], messages[1:]
    left, kept = limit - count(system), []
    for m in reversed(rest):                     # newest first
        if count(m) > left:
            break                                # no gaps in the conversation
        left -= count(m)
        kept.append(m)
    return [system] + kept[::-1]

chat = [{"text": "You are helpful"}, {"text": "Hi there"}, {"text": "Hello how can I help"},
        {"text": "What is a heap"}, {"text": "A tree with the smallest item on top"}]
print([m["text"] for m in fit(chat, 15)])
```

It is a window from the end: O(number of messages). A good follow-up: make a short summary of the messages that are cut.

## Put requests into batches
**Task.** A GPU works best with several requests at once. Collect requests until the batch is full, or until the first one has waited too long.

```python run When does each batch start?
def batches(arrivals, size, wait):
    """arrivals: sorted times. A batch starts when it is full, or `wait` after its first request."""
    out, now = [], []
    for t in arrivals:
        if now and t > now[0] + wait:
            out.append((now[0] + wait, now))
            now = []
        now.append(t)
        if len(now) == size:
            out.append((t, now))
            now = []
    if now:
        out.append((now[0] + wait, now))
    return out

print(batches([0, 1, 2, 9, 30], size=3, wait=5))
```

@trick Two conditions, the first one wins
"Full or too old" appears everywhere: batches for a GPU, writing logs to disk, sending events. Check both when a new item arrives, and do not forget the rest at the end.
@end

## Common mistakes
- **A limit that is too low.** Then users get answers to other questions. This is worse than no cache.
- **Mixing vectors of different models.** They cannot be compared. Store the name of the model with each vector.
- **Cutting a conversation in the middle** and leaving gaps.

## Where to go next
The loop around the model, with tools: [Agents and tool calls](#pt-agent).

## Practise
{{semantic_cache}} {{top_k_docs}} {{chunk_tokens}}
