title: All neural network tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Code in one line each
| Part | The core line |
|---|---|
| [Gradient of the scores](#nn-loss) | `p - one_hot`, divided by N |
| [Back through a product](#nn-basics) | `w` gets `h.T @ g`, `h` gets `g @ w.T` |
| [Back through ReLU](#nn-basics) | `g * (z > 0)` |
| [Cross-entropy](#nn-loss) | `-(x - logsumexp(x))[np.arange(n), t].mean()` |
| [Adam](#nn-optim) | `w -= lr * m_hat / (sqrt(v_hat) + eps)` |
| [Layer norm](#nn-layers) | `(x - mean) / sqrt(var + eps)` over the last axis |
| [Convolution size](#nn-layers) | `(H + 2 * pad - K) // stride + 1` |
| [PyTorch step](#nn-torch) | `zero_grad`, `backward`, `step` |
| [First loss](#nn-debug) | about `log(C)` |

## Every trick
@@TRICKS Neural networks@@

## Before you say "done"
1. Does each gradient have the shape of its weight?
2. Did you check one gradient with a small change?
3. Can the model learn five rows by heart?
4. Training and prediction: what is different?
