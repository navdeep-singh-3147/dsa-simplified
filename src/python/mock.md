title: Mock interview
lead: The interviewer asks, you answer aloud, then you compare with a strong answer. Take one problem from the first question to the last follow-up.
---
@interview Array round
T: 0
Q: You have a list with the daily change of a metric, some up, some down. How many periods of consecutive days have a total change of exactly k?
W: Okay, so I'd use a sliding window and move the two ends until the sum is k.
S: Let me repeat it. I get a list of whole numbers, positive and negative, and I count the subarrays that add up to exactly k. Two questions: how long can the list be, and can k be 0 or negative?
N: You repeated the task, and you noticed the negative numbers. That one word rules out the sliding window.
---
T: 3
Q: Up to 100,000 days, and yes, k can be anything. Give me an example.
W: For [1, 2, 3] and k = 3 it's 2.
S: For [1, 2, 3, -3, 3] and k = 3 I count five: [1, 2], [3], [1, 2, 3, -3], [3, -3, 3] and the last [3]. An unusual one is [0, 0] with k = 0, which gives 3.
N: The example has a negative number and overlapping answers. A second one covers the zero case.
---
T: 6
Q: How would you solve it?
W: Two loops. It's O(n²).
S: The simple way fixes a start and adds to the right, O(n²). With 100,000 days that is 5 billion steps, too slow. What repeats is the adding. With running totals, each subarray sum is one total minus an earlier total. So at each day I need to know how often the earlier total "total minus k" has appeared. A dict of counts gives me that in O(1).
C: 0
N: Slow way, why it fails with a number, the repeated work, and the tool. This is the most important answer of the round.
---
T: 11
Q: Good. Write it.
W: (Types in silence for eight minutes.)
S: I start the dict with {0: 1}, for subarrays that begin at day 0. In the loop: add x to the total, look up total minus k, then store the total. I look up first, because with k = 0 the total would otherwise find itself.
C: 1
N: You explained the two lines where people make mistakes, while you wrote them.
---
T: 20
Q: Are you sure that it works?
W: Yes, I think so.
S: Let me run [1, 2, 3] with k = 3. Totals are 1, 3, 6. At 1 I look for -2: no. At 3 I look for 0: seen once, count 1. At 6 I look for 3: seen once, count 2. Right. For the empty list the loop does not run, and it returns 0.
N: Real values and one edge case, without being asked for them. You found out, you did not hope.
---
T: 24
Q: What are the time and space?
W: O(n).
S: Time is O(n), because each day needs one lookup and one store. Space is O(n), because in the worst case every running total is different. The lookups are O(1) on average.
N: Both numbers, each with a reason.
---
T: 26
Q: Now I want the length of the longest such period, not the count.
W: I'd store all positions in a list for each total.
S: Then I store the first index of each total, and I never overwrite it, because the earliest start gives the longest period. The dict starts with {0: -1}, so a period from day 0 has the right length. The answer is the maximum of i minus the stored index.
C: 2
N: You changed what the dict stores and gave the reason. No rewrite was needed.
---
T: 31
Q: Suppose all values are positive. Would you change something?
W: No, it still works.
S: It still works. But then the totals only grow, so a sliding window also works, for the count and for the length. It needs O(1) space instead of O(n). If memory matters, I'd use it.
C: 3
N: You know when each pattern fits, and you compare them by cost.
---
T: 35
Q: Last one. The numbers come from a stream that never ends. What happens to your solution?
W: It would run out of memory.
S: The count can be updated for each new number, but the dict grows without end. I'd ask whether only the last N days matter. If so, I also keep the running totals in a queue. When a total becomes too old, I lower its count in the dict and delete it at 0.
N: You named the weak point, asked for the missing rule, and gave a design that follows from it.
@end

## Mark yourself after the round
| Question | Yes means |
|---|---|
| Did you ask a question that could change your solution? | You read the question like an engineer |
| Did you name the slow way with its cost? | You always have a correct start |
| Did you talk while you wrote? | They can help you |
| Did you test before they asked? | They trust your code |
| Did you give a reason for each Big O? | You understand it and did not learn it by heart |

With four or five times yes, you are ready. For the ones you missed, read [the 35-minute method](#how-to-solve) again.
