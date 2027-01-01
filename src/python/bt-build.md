title: Build it step by step
lead: Add only what is allowed. Then every finished result is correct, and you never have to check it.
---
## The idea
Write a sentence, but choose each word only from those that are correct at this place. At the end the sentence is correct by itself. This is much faster than writing all possible sentences and throwing away the wrong ones.

## Worked example 1: valid brackets
@ladder generate_parentheses

@dry generate_parentheses

@trick Ask when a step is allowed
Turn the rule for the **whole** text into a rule for **one step**. "Equal numbers and never negative" becomes: `(` while fewer than n are used, `)` while something is open.
@end

## Worked example 2: cut a text
@ladder palindrome_partition

@dry palindrome_partition

@trick First part, then the rest
For every task "split this text into parts that are ...", choose the end of the first part, check it, and call yourself with the rest.
@end

## Worked example 3: a text with rules for each part
@ladder restore_ips

@dry restore_ips

## Go deeper: split into known words
Many branches come to the same place. So remember the result for each place. This is the bridge to dynamic programming.

@ladder word_break_all

@dry word_break_all

@trick @cache on the inner function
If the same state is reached on several ways, and the result depends only on the state, one line makes it fast. The arguments must be numbers, texts or tuples, no lists.
@end

## Common mistakes
- **Checking the finished result** in place of each step.
- **`range(start, len(s))`** for the end of a part. The end must be able to reach `len(s)`.
- **Forgetting the last part.**

## Practise
{{generate_parentheses}} {{palindrome_partition}} {{restore_ips}} {{word_break_all}}
