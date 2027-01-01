title: All AI tool tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Code in one line each
| Part | The core line |
|---|---|
| [Chunks with overlap](#practical) | `range(0, n, size - overlap)` |
| [Inverted index](#pt-search) | `index[word][doc] = count` |
| [Rank fusion](#practical) | `score[d] += 1 / (60 + place)` |
| [MMR](#pt-search) | `lam * rel - (1 - lam) * largest similarity` |
| [Backoff](#pt-reliable) | `min(cap, base * 2 ** i)`, plus a random part |
| [Calls in parallel](#pt-reliable) | `Semaphore(limit)` and `gather` |
| [JSON in a text](#pt-agent) | `raw_decode(text, text.index("{"))` |
| [Agent loop](#pt-agent) | `for _ in range(max_steps)`: ask, run, add the result |
| [Judge](#pt-eval) | Kappa, and both orders |
| [Is it luck?](#pt-eval) | Bootstrap on the differences |

## Every trick
@@TRICKS AI tools@@

## Before you say "done"
1. What happens with an empty input, and with an error?
2. Is there a limit for time, steps and cost?
3. Can you test it without the network?
4. How would you measure that it works?
