"""(regex, name, plain explanation). The first use on each page becomes a tappable word."""
T=[
(r'subarrays?','Subarray','A piece of the array with no gaps, such as [2, 3] in [1, 2, 3, 4]. [1, 3] is not a subarray, because it skips 2.'),
(r'subsequences?','Subsequence','Some elements in their original order. Gaps are allowed: [1, 3] is a subsequence of [1, 2, 3, 4].'),
(r'substrings?','Substring','A piece of a text with no gaps, such as "bcd" in "abcde". It is the same as a subarray, but for text.'),
(r'immutable','Immutable','It cannot be changed after it was made. Every change builds a new one.'),
(r'prefix(?:es)?(?! sum)','Prefix','The beginning of a text or list, such as "to" in "token".'),
(r'in[- ]place','In place','Change the given array itself, and do not build a second array.'),
(r'hash maps?','Hash map','A dict in Python. It finds a key in about the same short time, however many keys it holds.'),
(r'amorti[sz]ed','Amortised','The average cost per operation over many operations. One may be slow, but it is rare enough that the average stays small.'),
(r'brute[- ]force','Brute force','The simplest solution that tries everything. It is correct but usually slow.'),
(r'edge cases?','Edge case','An unusual input that often breaks code, such as an empty list, one element, or all values equal.'),
(r'invariants?','Invariant','A sentence about your variables that is true at the start of every loop round. If you can say it, your loop is usually correct.'),
(r'broadcasting','Broadcasting','NumPy stretches a smaller array to fit a larger one, without copying it, so that you need no loop.'),
(r'vectori[sz]ed','Vectorised','One NumPy operation works on the whole array at once, in fast compiled code, in place of a Python loop.'),
(r'embeddings?','Embedding','A list of numbers that stands for the meaning of a text or an image. Similar meanings get similar numbers.'),
(r'cosine similarity','Cosine similarity','How closely two vectors point in the same direction. 1 is the same direction, 0 is unrelated.'),
(r'stable','Stable sort','Items that compare as equal keep their original order.'),
]
