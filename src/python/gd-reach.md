title: How far can you get?
lead: Walk once through the list and keep the farthest point that you can reach. No decision about single jumps is needed.
---
## The idea
You cross a river on stones. From each stone you can jump a certain distance. You do not have to plan the exact way. As long as the farthest stone that you **could** reach keeps moving ahead of you, you are fine.

```python run Can you reach the end?
def can_reach(nums):
    far = 0
    for i, n in enumerate(nums):
        if i > far:                  # this place is out of reach
            return False
        far = max(far, i + n)
    return True

print(can_reach([2, 3, 1, 1, 4]), can_reach([3, 2, 1, 0, 4]))
```

**Why is it right?** If you can reach place 7, you can also reach every place before it, with a shorter jump. So one number describes everything.

## Worked example 1: the fewest jumps
@ladder jump_ii

@dry jump_ii

@trick A ring is a part of the list
All places that need the same number of jumps stand next to each other. So this is a breadth-first search without a queue: two borders are enough.
@end

## Worked example 2: once around
@ladder gas_station

@dry gas_station

@trick A failed start rules out everything in between
You arrived at each station between with something in the tank, or with 0. Starting there means starting with 0. So it can only be worse. [Maximum subarray](#kadane) uses the same argument: throw away a negative beginning.
@end

## The same idea: cover a distance
**Task.** Water taps along a garden from 0 to n. Tap i waters from `i − r[i]` to `i + r[i]`. How few taps are enough? For each start point, note the farthest end. Then it is Jump Game II.

```python run Fewest taps
def fewest_taps(n, ranges):
    reach = [0] * (n + 1)
    for i, r in enumerate(ranges):
        left = max(0, i - r)
        reach[left] = max(reach[left], i + r)
    taps = end = far = 0
    for i in range(n):
        far = max(far, reach[i])
        if i == end:
            if far <= i:
                return -1                # a gap that nobody waters
            taps, end = taps + 1, far
    return taps

print(fewest_taps(5, [3, 4, 1, 1, 0, 0]), fewest_taps(3, [0, 0, 0, 0]))
```

## Common mistakes
- **Jumping from the last place.** Stop the loop before it.
- **`if i == end` before updating `far`.** The current place counts too.
- **Not setting the tank to 0** after a new start.
- **Trying all starts in a circle.** One pass and the total sum are enough.

## Practise
{{jump_ii}} {{gas_station}} {{jump_game}}
