title: Count in a time window
lead: How many requests in the last minute? Old times leave at the front, new ones come in at the end.
---
## The idea
A night club lets in 100 people per hour. The doorman writes down the time of each guest. Before he lets in the next one, he crosses out all times that are more than an hour old, and counts the rest.

## Worked example 1: count the visits
@ladder hit_counter

@dry hit_counter

@trick A ring does not grow
`t % 300` always gives one of 300 places. So the memory is fixed. Store the second next to the number, and you see whether the place is from an older round.
@end

## Worked example 2: a limit for each user
@ladder rate_limiter

@dry rate_limiter

## Four ways to limit requests
| Way | Idea | Good | Bad |
|---|---|---|---|
| Fixed window | One counter for each minute | Tiny and fast | Twice the limit is possible at the border |
| Sliding log (above) | Times in a queue | Exact | Memory grows with the limit |
| Sliding counter | This minute plus a part of the last one | Small, almost exact | An estimate |
| Token bucket | A bucket fills slowly, each request takes from it | Allows short peaks, the usual choice | Two numbers to explain |

### The token bucket in code
The bucket holds at most `size` tokens and gets `rate` new ones each second. A request with the cost c needs c tokens. For language models, c can be the number of text tokens of the request.

```python run Token bucket
class Bucket:
    def __init__(self, size, rate):
        self.size, self.rate = size, rate
        self.level, self.last = size, 0

    def allow(self, now, cost=1):
        self.level = min(self.size, self.level + (now - self.last) * self.rate)   # fill up
        self.last = now
        if self.level < cost:
            return False
        self.level -= cost
        return True

b = Bucket(size=100, rate=10)                       # 100 at once, 10 more per second
print(b.allow(0, 80), b.allow(1, 50), b.allow(4, 50), b.level)
```

@trick Compute it when somebody asks
The bucket is not filled by a clock in the background. At each request, you compute how much was added since the last one. This trick makes many "every second" problems simple.
@end

@say With many servers
"Each server sees only a part of the requests. So the state of a user is in Redis, and reading and changing it happens in one atomic step, for example with a small script. If Redis is down, I decide before: let requests through, or block them."
@end

## Common mistakes
- **`<` or `<=` at the border.** Is a request exactly 10 seconds ago still inside? Write one example down.
- **Counting blocked requests.** Then a user who tries again and again is never free.
- **Users that never come back.** Their empty queues stay in the dict. Remove them from time to time.

## Practise
{{hit_counter}} {{rate_limiter}}
