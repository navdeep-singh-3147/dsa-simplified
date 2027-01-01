title: Threads, processes and async
lead: "What is the GIL?" is a classic question. The good answer is not a definition, but a decision: which of the three do you use for which job?
---
## The idea
A kitchen with one cook.

- **Async:** one cook, many pots. While the water heats up, he cuts onions. Nobody waits for a pot.
- **Threads:** several cooks, but only **one knife**. They take turns. It helps if most of the time they wait for an oven.
- **Processes:** several kitchens, each with its own cook and its own knife. They really cook at the same time, but carrying the food between them takes time.

The one knife is the **GIL** (global interpreter lock): in normal Python, only one thread runs Python code at any moment.

## Which one?
| The job | Use | Why |
|---|---|---|
| Hundreds of calls to an API | `asyncio` | Waiting costs almost nothing |
| A few calls, library without async | `ThreadPoolExecutor` | The GIL is free while a thread waits |
| Heavy computing in pure Python | `ProcessPoolExecutor` | Each process has its own GIL |
| Heavy computing with NumPy or PyTorch | Nothing, or threads | They leave the GIL in their inner loops, and use several cores themselves |

@trick One question: waiting or computing?
"Does the program wait, or does it compute?" Waiting: async or threads. Computing: processes or NumPy. With this question you can answer every variant.
@end

### And the new Python without the GIL?
Since version 3.13 there is a second build of Python without the GIL, and in 3.14 it is officially supported. It is not the normal one, and single threads run a bit slower in it. In an interview: "I know it, and until our libraries support it, I plan with the GIL."

## Threads
```python run Four downloads, each waits 0.1 seconds
from concurrent.futures import ThreadPoolExecutor
import time

def load(name):
    time.sleep(0.1)                          # like waiting for a server
    return name.upper()

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as pool:
    print(list(pool.map(load, ["a", "b", "c", "d"])))       # in the order of the input
print("all together in", round(time.perf_counter() - start, 1), "seconds")
```

### Does the GIL make my code safe?
No. `n += 1` is three steps: read, add, write. Another thread can come in between. Here the break is forced, so that you can see it:

```python run A lost update, and the lock
import threading, time

class Counter:
    def __init__(self):
        self.n, self.lock = 0, threading.Lock()
    def unsafe(self):
        old = self.n
        time.sleep(0.001)                    # another thread comes in here
        self.n = old + 1
    def safe(self):
        with self.lock:                      # only one thread at a time
            self.unsafe()

for name in ("unsafe", "safe"):
    c = Counter()
    threads = [threading.Thread(target=getattr(c, name)) for _ in range(10)]
    for t in threads: t.start()
    for t in threads: t.join()
    print(name, "counted all 10:", c.n == 10)
```

@trick Lock the data, not the work
Hold a lock only for the few lines that read and write the shared value. Never call an API while you hold it. Better still, use a `queue.Queue`, or give each thread its own data and join the results at the end.
@end

A **deadlock**: thread 1 has lock A and waits for B, thread 2 has B and waits for A. The cure: always take the locks in the same order.

## Async
`async def` makes a coroutine. `await` says: "I wait here, others may run."

```python run One after the other, or together
import asyncio, time

async def ask(q):
    await asyncio.sleep(0.1)                 # like waiting for a model
    return q.upper()

async def main():
    start = time.perf_counter()
    for q in "abc":
        await ask(q)                         # waits for each one
    one = time.perf_counter() - start
    start = time.perf_counter()
    out = await asyncio.gather(*(ask(q) for q in "abc"))     # all at once
    two = time.perf_counter() - start
    print(out, f"{one:.1f} against {two:.1f} seconds")

asyncio.run(main())
```

Three rules:

@steps
1. Calling `ask("a")` runs nothing. It must be awaited, or given to `gather` or `create_task`.
2. **Never block.** `time.sleep`, `requests.get` or a long computation stops **everything**, because there is only one thread. Use `await asyncio.sleep`, `httpx`, or `await asyncio.to_thread(f)`.
3. Limit how many run at the same time, with a [semaphore](#pt-reliable).
@end

```python run One call that blocks, moved to a thread
import asyncio, time

def old_library():
    time.sleep(0.1)
    return "done"

async def main():
    start = time.perf_counter()
    print(await asyncio.gather(*(asyncio.to_thread(old_library) for _ in range(3))))
    print(round(time.perf_counter() - start, 1), "seconds")

asyncio.run(main())
```

### A queue with workers
```python run Three workers, one queue
import asyncio

async def worker(queue, out):
    while True:
        q = await queue.get()
        out.append(q * q)
        queue.task_done()

async def main():
    queue, out = asyncio.Queue(maxsize=10), []       # maxsize: the producer waits if it is full
    workers = [asyncio.create_task(worker(queue, out)) for _ in range(3)]
    for i in range(6):
        await queue.put(i)
    await queue.join()                               # until everything is done
    for w in workers:
        w.cancel()
    print(sorted(out))

asyncio.run(main())
```

## Processes
```python heavy.py
from concurrent.futures import ProcessPoolExecutor

def count_primes(limit):
    return sum(all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(2, limit))

if __name__ == "__main__":                   # needed: each process loads this file again
    with ProcessPoolExecutor() as pool:
        print(sum(pool.map(count_primes, [200_000] * 8)))
```

Arguments and results are sent as bytes (pickle). So a lambda cannot be sent, and large arrays cost time. Send a file name or an index, and not the data.

@say "Explain the GIL in one minute"
"In CPython, a lock lets only one thread run Python code at a time. It protects the counters that Python uses to free memory. So threads do not speed up computing, but they help with waiting, because the lock is released there. For computing I use processes or NumPy. And it does not replace my own locks, because one line of Python can be several steps."
@end

## Common mistakes
- **`requests` inside an `async` function.** The most common bug in FastAPI services.
- **Threads for pure Python computing.** It gets slower, not faster.
- **Forgetting `await`.** You get a coroutine object in place of the result.
- **`gather` with 10,000 calls** and no limit.
- **No `if __name__ == "__main__":`** with processes.

## Practise
{{rate_limiter}} {{retry}}
