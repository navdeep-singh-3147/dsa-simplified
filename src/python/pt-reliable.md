title: Reliable calls
lead: A model API is slow, sometimes down, and limits how often you may call it. Retry, time limits, and many calls at the same time.
---
## The idea
You call a busy restaurant. If nobody answers, you do not press "redial" a hundred times. You wait one minute, then two, then four. And if they say "this number does not exist", you do not call again at all.

| What goes wrong | Repeat? |
|---|---|
| Too many requests (429) | Yes, after the time that the server tells you |
| Timeout, server error (500, 503) | Yes, with waiting |
| Wrong key (401), wrong input (400) | **No.** It will fail again |
| The answer is not valid JSON | Yes, with the error message in the prompt |

## Worked example
@ladder retry

@dry retry

@trick Pass sleep and clock as arguments
`retry(f, sleep=time.sleep)`. In a test you give it a list that only records the numbers. Your test then runs in a millisecond, and interviewers love it.
@end

@trick Add a random part
`wait * random.uniform(0.5, 1.5)`. This is called jitter. Without it, all clients that failed together come back at the same second, and the server falls over again.
@end

## Many calls at the same time
1,000 prompts, each takes one second. One after the other, that is 17 minutes. Most of the time you only wait, so send many at once. But not 1,000: the server allows only some.

```python run At most three at the same time
import asyncio, time

active = peak = 0

async def model(prompt):                             # a stand-in for the real call
    global active, peak
    active += 1
    peak = max(peak, active)
    await asyncio.sleep(0.05)
    active -= 1
    return prompt.upper()

async def run_all(prompts, limit):
    gate = asyncio.Semaphore(limit)                  # a room with `limit` chairs
    async def one(p):
        async with gate:                             # wait for a free chair
            try:
                return await asyncio.wait_for(model(p), timeout=1)
            except asyncio.TimeoutError:
                return None                          # one failure must not stop the others
    return await asyncio.gather(*(one(p) for p in prompts))      # results in the order of the prompts

start = time.perf_counter()
print(asyncio.run(run_all(list("abcdefghi"), 3)))
print("at the same time:", peak, "  about", round(time.perf_counter() - start, 1), "seconds in place of 0.45")
```

@trick Semaphore and gather
The semaphore limits how many run. `gather` returns the results in the order of the input, no matter which one is ready first. These two lines answer most questions on this topic.
@end

With threads, the same looks like this. It is fine when your client library has no `async` version.

```python run The same with threads
from concurrent.futures import ThreadPoolExecutor
import time

def model(prompt):
    time.sleep(0.02)
    return prompt.upper()

with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(model, "abcdef")))           # also in the order of the input
```

@say "Threads, async or processes?"
"Waiting for a network: async or threads. Python runs only one thread at a time, but while it waits, others can work. Heavy computing in Python: processes. NumPy and PyTorch release the lock in their inner loops, so threads can help there."
@end

## Streaming
Users want to see the first words at once. A generator passes on each piece when it arrives.

```python run Pass on complete sentences only
def sentences(pieces):
    """Join small pieces into sentences, for example for text to speech."""
    buffer = ""
    for p in pieces:
        buffer += p
        while (i := buffer.find(". ")) >= 0:
            yield buffer[:i + 1]
            buffer = buffer[i + 2:]
    if buffer:
        yield buffer                                 # do not forget the rest

print(list(sentences(["Hel", "lo. How", " are you? I am f", "ine. By", "e"])))
```

A harder version is [stop words in a stream](#text-ai), where the stop word can be cut into two pieces.

## Limits and caches
Two tools that belong here are built on other pages: a [rate limiter](#de-time) for "at most n calls per minute", and an [LRU cache](#de-cache) for "the same question again".

## Common mistakes
- **`except Exception: pass`.** Errors disappear.
- **No time limit.** One call that hangs blocks everything.
- **Repeating an action that is not safe to repeat.** Sending an email twice is bad. Give each action an id, and let the server ignore the second one.
- **`gather` without a limit.** A thousand calls at once give a thousand 429 errors.

## Practise
{{retry}} {{rate_limiter}} {{stop_stream}} {{lru_cache}}
