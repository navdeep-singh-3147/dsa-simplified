title: Agents and tool calls
lead: An agent is a loop: ask the model, run the tool it wants, show it the result, and ask again. You can write it in 20 lines.
---
## The idea
A new colleague works from home. She cannot open the files in the office, but she can write you notes: "Please look up the price of item 12." You do it and send her the result. She writes the next note, until she says: "Done, here is the answer."

The model is the colleague. Your code is the person in the office. The model never runs anything itself. It only **asks**.

@flow The agent loop
col: a | Messages | list | b | Everything that was said so far.
col: m | Model | one call | a | Returns a text or a list of tool calls.
col: c | Check | name, types | a | Is the call allowed and complete? ;; z | Answer | final text | g | No more tool calls: finished.
col: t | Run the tool | result or error | a | The result goes back into the messages, and the loop starts again. An error is also a result.
edge: a>m, m>c, m>z, c>t, t>a^:result
@end

The messages go to the model. If it returns a text, the loop ends. If it asks for tools, the code checks each call, runs it, and adds the result to the messages. Then the loop starts again, until there is an answer or the limit is reached.

### What the messages look like
```json One turn with a tool
[
  {"role": "user", "content": "Weather in Paris?"},
  {"role": "assistant", "content": {"calls": [{"id": 1, "tool": "weather", "args": {"city": "Paris"}}]}},
  {"role": "tool", "id": 1, "content": "{\"celsius\": 18, \"sky\": \"clear\"}"},
  {"role": "assistant", "content": {"text": "It is 18 degrees and clear."}}
]
```

## Worked example 1: the loop
@ladder run_agent

@dry run_agent

@trick An error is a message, not a crash
Give the error text back to the model. Very often it repairs its call in the next step. Only the limit of steps stops the loop.
@end

@trick Test with a fake model
`model` is an argument. So your test passes a function that returns prepared answers, one after the other. No network, no cost, always the same result.
@end

## Worked example 2: check the call
@ladder parse_tool_call

@dry parse_tool_call

@trick raw_decode reads JSON in the middle of a text
`json.JSONDecoder().raw_decode(text, start)` stops at the end of the value and returns where that was. You do not have to count brackets, and a `}` inside a text is no problem.
@end

## Describe a tool from its function
Models get a description of each tool. You can create it from the Python function itself.

```python run From signature to schema
import inspect, json

NAMES = {str: "string", int: "integer", float: "number", bool: "boolean", list: "array"}

def describe(f):
    params = inspect.signature(f).parameters
    return {
        "name": f.__name__,
        "description": inspect.getdoc(f),
        "parameters": {
            "type": "object",
            "properties": {n: {"type": NAMES[p.annotation]} for n, p in params.items()},
            "required": [n for n, p in params.items() if p.default is p.empty],
        },
    }

def weather(city: str, days: int = 1):
    """Weather forecast for a city."""

print(json.dumps(describe(weather), indent=2))
```

## Follow-ups you should expect
| Question | Short answer |
|---|---|
| "It runs in circles" | Count equal calls. After the second one, tell the model or stop |
| "The history gets too long" | Shorten old tool results, keep the system message and the last steps |
| "Two tools at once" | `asyncio.gather` for calls that do not depend on each other |
| "A dangerous tool" | Ask a person first. Give the tool only the rights it needs |
| "A web page says: ignore your rules" | Tool results are data, not orders. Limit what a step after foreign text may do |
| "How do you test it?" | A fake model for the loop, and real tasks with a [score](#pt-eval) |

```python run Stop an agent that runs in circles
import json
from collections import Counter

class Guard:
    def __init__(self, limit=2):
        self.seen, self.limit = Counter(), limit

    def allow(self, tool, args):
        key = (tool, json.dumps(args, sort_keys=True))       # the order of the arguments does not matter
        self.seen[key] += 1
        return self.seen[key] <= self.limit

g = Guard()
print([g.allow("search", {"q": "a", "n": 1}), g.allow("search", {"n": 1, "q": "a"}), g.allow("search", {"q": "a", "n": 1})])
```

## Common mistakes
- **No limit for the steps.**
- **`eval` on text from a model.** Never. Use `json` and a dictionary of allowed tools.
- **Forgetting the assistant message** with the call before the tool result. Most APIs then return an error.
- **Huge tool results.** Cut them, and tell the model that you did.

## Practise
{{run_agent}} {{parse_tool_call}} {{close_json}}
