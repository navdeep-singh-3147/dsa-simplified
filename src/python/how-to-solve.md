title: How to solve a problem in 35 minutes
lead: Six steps that work for every coding problem. They stop you from coding too early, and they show the interviewer how you think.
---
## Why you need a method
Most people who fail a coding round know the algorithm. They misread the question, start typing after one minute, or go silent for ten. A fixed order of steps prevents all three.

@pic minutes

You spend 15 minutes before the first line of code. That feels slow, but the code then takes 12 minutes and not 30.

## Step 1. Understand
Ask only questions whose answer changes your solution. For arrays, these five are enough:

| Ask | Because |
|---|---|
| Is it sorted? | Sorted means two pointers or binary search |
| Can numbers be negative? | Negative numbers break the sliding window for sums |
| Can values repeat? | You may have to skip duplicates |
| How long can it be? | It tells you which Big O is fast enough |
| May I change the input? | If yes, you can sort or work in place |

Then say what you return for an empty list. Many bugs hide there.

## Step 2. Work an example by hand
Take 5 to 7 numbers. Solve it on paper and **watch what your hand does**. Often your hand already uses the fast way.

```text Example: subarrays that add up to 5
nums = [2, 3, 1, 4, 5]     k = 5

[2, 3]   = 5   yes
[1, 4]   = 5   yes
[5]      = 5   yes
answer 3

unusual input: [5, 0]   ->  [5] and [5, 0], so the answer is 2 and not 1
```

## Step 3. Say the slow way
"The simplest way is to check every pair, which is O(n²)." This one sentence shows that you understood the question, and it gives you something correct to improve.

## Step 4. Find the fast way
Ask yourself: **which work do I repeat?** Then pick the tool that removes it.

| The repeated work | The tool |
|---|---|
| Searching for a value again and again | [Hash map](#hash-lookup) |
| Adding up almost the same numbers | [Sliding window](#sliding-window) or [prefix sums](#prefix-sums) |
| Comparing pairs in a sorted list | [Two pointers](#two-pointers) |
| Asking "what was the best so far?" | [Running best](#kadane) |
| Comparing everything with everything | [Sort first](#sort-first) |

Say the plan in two sentences and check it: "I keep a dict of running totals. Shall I code it?" If the plan is wrong, most interviewers will tell you now, when it costs nothing.

## Step 5. Write the code
Use this order. It avoids an empty screen:

@steps
1. Write the function name, the inputs and the `return` line.
2. Set up your variables, each with a clear name.
3. Write the loop with only its first line.
4. Fill in the body.
5. Handle the empty list, if the code does not already.
@end

@trick Say the loop rule before you write the loop
Finish this sentence: "At the start of each round, ...". For example: "At the start of each round, `seen` holds every number before index `i`." It tells you what to initialise and in which order to update. This rule is called an invariant.
@end

## Step 6. Test like a computer
Do not say "I think it works". Point at a line, say the values, and continue:

```text A dry run that you can write in an interview
two_sum([3, 2, 4], 6)

i  x  need  seen before      result
0  3  3     {}               not found, store 3
1  2  4     {3: 0}           not found, store 2
2  4  2     {3: 0, 2: 1}     found, return [1, 2]
```

Then test the inputs that break array code most often:

- the empty list and a list with one element
- all values equal
- the answer at the very start or the very end
- negative numbers and zeroes

## How it sounds
@live Two Sum, the first ten minutes
I: Given a list of numbers and a target, return the positions of two numbers that add up to the target.
Y: So I return positions, not values. Can there be several correct pairs? And is the list sorted?
I: Exactly one pair, and it's not sorted.
Y: For `[3, 2, 4]` and target 6, the answer is `[1, 2]`. It is not `[0, 0]`, because I can't use the 3 twice. The simple way checks all pairs, O(n²).
N: One example has settled the question and found the trap.
I: Can you do better?
Y: For each number I search for its partner, `target - x`. That search is the repeated work. With a dict from number to index, the search costs O(1), so the total is O(n) time and O(n) space. Shall I write it?
I: Go ahead.
Y: I look up before I store. Otherwise a number could find itself.
N: You named the repeated work, the tool, the cost and the trap before you typed anything.
@end

## When you are stuck
Silence is the worst choice. Do one of these aloud:

1. **Make the input smaller.** Solve it for 2 elements, then 3. What changed?
2. **Pretend that it is sorted.** Would that help? If yes, can you sort it?
3. **Pretend that you have a dict.** What would you look up?
4. **Go backwards.** Start from the last element, or from the answer.
5. **Give the slow solution** and code it. A working O(n²) is better than an unfinished O(n).

@say A sentence for the moment when you are lost
"I see that I repeat the search for each element. I'm looking for a way to remember it. Let me try a smaller example." The interviewer now knows where you are and can help.
@end

## Mistakes that cost the offer
| Mistake | Do this |
|---|---|
| Coding before the plan is agreed | Say two sentences and wait for a yes |
| Names such as `a`, `b`, `temp2` | `left`, `right`, `total`, `best` |
| Ignoring a hint | Stop, repeat the hint aloud, and use it |
| Saying "done" without a test | Dry run one normal and one unusual input |
| Forgetting time and space | Say both before they ask |
