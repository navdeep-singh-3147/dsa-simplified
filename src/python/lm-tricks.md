title: All transformer tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Code in one line each
| Part | The core line |
|---|---|
| [Attention](#lm-attention) | `softmax(q @ k.T / sqrt(d)) @ v` |
| [Causal mask](#lm-attention) | `s = where(triu(ones, 1), -inf, s)` |
| [Split into heads](#lm-heads) | `reshape(B, T, H, n).transpose(0, 2, 1, 3)` |
| [Join the heads](#lm-heads) | `transpose(0, 2, 1, 3).reshape(B, T, D) @ wo` |
| [RoPE](#lm-position) | Turn pairs of `q` and `k` by position × speed |
| [KV cache](#lm-cache) | Append `k` and `v`, scores for one row, no mask |
| [Top-p](#lm-generate) | Keep a token if the sum before it is below p |
| [Loss](#lm-train) | `cross_entropy(scores[:-1], tokens[1:])` |
| [LoRA](#lm-train) | `x @ W + scale * (x @ A) @ B`, B starts at 0 |
| [DPO](#lm-train) | `logaddexp(0, -beta * (gain_good - gain_bad))` |
| [8 bits](#lm-cache) | `round(w / scale)`, `scale = max(abs(row)) / 127` |
| [Block](#lm-debug) | `x = x + attention(norm(x))`, `x = x + network(norm(x))` |

## Every trick
@@TRICKS Transformers and LLMs@@

## Before you say "done"
1. Change the last token: do earlier results stay the same?
2. Does each row of the weights add up to 1?
3. Does `heads=1` give the simple attention?
4. Is the first loss about log(V)?
