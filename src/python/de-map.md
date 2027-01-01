title: Which pattern do I use?
lead: Ask what has to be forgotten, and in which order. That decides the second structure.
---
## Ask these questions, from top to bottom
@choose
col: Is the space limited? | Somebody has to leave.
de-cache | LRU | The longest not used
de-cache | LFU | The fewest uses
col: Does time matter? | The last 5 minutes, old entries.
de-time | Queue of times | Old ones leave at the front
de-time | Counters in a ring | One number for each second
col: Are old versions needed? | The value at an earlier time.
de-more | Store the changes | Binary search by time
col: Several sources? | The newest of many lists.
de-more | Heap with the fronts | Merge and stop early
col: A random or similar item? | Not an exact key.
de-basics | Dict and list | Random in O(1)
de-ai | Vectors | Similar questions
@end

## Clue words
| Words in the question | Two structures |
|---|---|
| "least recently used" | dict + [doubly linked list](#de-cache) |
| "least frequently used" | dict + [one ordered group for each count](#de-cache) |
| "random in O(1)" | dict + [list](#de-basics) |
| "in the last n seconds" | dict + [queue](#de-time) |
| "minimum in O(1)" | stack + [smallest so far](#st-design) |
| "median at any time" | [two heaps](#hp-two) |
| "value at time t", "snapshot" | dict + [sorted list](#de-more) |
| "newest posts of many people" | dict + [heap](#de-more) |
| "starts with" | [trie](#ti-basics) |

## Design in a coding round or in a system design round?
| Coding round | System design round |
|---|---|
| One process, one class | Many servers |
| O(1) or O(log n) for each method | Requests per second, memory, failures |
| You write the code | You draw boxes and explain |
| At the end: "what if it does not fit on one machine?" | That is the start |

@trick Prepare the last question
For each design, have two sentences ready for "and with many servers?". Mostly: split the keys over the servers by a hash, and keep shared counters in one place such as Redis.
@end

## Three tests for every solution
1. Every method on an **empty** object.
2. The moment when it becomes **full**, and one more.
3. The **same key** twice.
