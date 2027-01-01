title: Evaluate and decode
lead: When an inner part must be finished first, put the outer work on a stack and come back to it.
---
## The idea
You cook dinner, and the phone rings. You put the pan aside, talk, and then go on exactly where you were. If the doorbell rings during the call, you put the call aside too. The last thing you put aside is the first one you go back to.

In code: at an opening bracket, **save the state and start new**. At a closing one, **take the saved state and add the result**.

## Worked example 1: numbers first, then the operator
**Task.** Compute a formula where the operator comes after its two numbers. It is called Reverse Polish Notation (RPN). It needs no brackets, and many compilers use it inside.

@ladder eval_rpn

@dry eval_rpn

@trick The right number comes off first
`b, a = stack.pop(), stack.pop()`. For `+` and `*` the order does not matter, so a wrong solution passes the first tests. Always try `3 - 5`.
@end

## Worked example 2: nested repeats
@ladder decode_string

@dry decode_string

## Worked example 3: times before plus
@ladder calculator

@dry calculator

@trick One extra character at the end
Add a `+` to the end of the formula. Then the last number is handled inside the loop, and you need no copy of the code after it.
@end

## Go deeper: with brackets
Combine both ideas. At `(`, save the sum and the sign. At `)`, go back.

```python run Plus, minus and brackets
def calculate(s):
    stack, total, sign, number = [], 0, 1, 0
    for c in s + "+":
        if c.isdigit():
            number = number * 10 + int(c)
        elif c in "+-":
            total += sign * number
            number, sign = 0, 1 if c == "+" else -1
        elif c == "(":
            stack.append((total, sign))         # put the outer work aside
            total, sign = 0, 1
        elif c == ")":
            total += sign * number              # finish the inner part
            before, outer = stack.pop()
            total, number, sign = before + outer * total, 0, 1
    return total

print(calculate("10 - (2 + 3 - (4 - 1))"))
```

## Common mistakes
- **`//` with negative numbers.** `-7 // 2` is -4 in Python, but most tasks want -3. Use `int(a / b)`.
- **Numbers with several digits.** `number = number * 10 + int(c)`.
- **Forgetting to reset** the number after the operator.
- **`eval(s)`.** It runs any code that is in the text. Say that this is dangerous, and do not use it.

## Practise
{{eval_rpn}} {{decode_string}} {{calculator}}
