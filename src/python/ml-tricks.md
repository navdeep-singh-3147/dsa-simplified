title: All classic ML tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Models in one line each
| Model | The core line |
|---|---|
| [Linear regression](#ml-regress) | `w -= lr * 2 / n * x.T @ (x @ w + b - y)` |
| [Logistic regression](#ml-regress) | `w -= lr * x.T @ (sigmoid(x @ w + b) - y) / n` |
| [K-means](#ml-cluster) | `labels = dist.argmin(1)`, then the mean of each group |
| [Nearest neighbours](#ml-cluster) | `np.argpartition(dist, k - 1, axis=1)[:, :k]` |
| [Naive Bayes](#ml-bayes) | `log(share) + sum of log((count + 1) / (total + words))` |
| [PCA](#ml-bayes) | `u, s, vt = svd(x - mean)`, then `vt[:k]` |
| [F1](#ml-metrics) | `2 * right / (real + predicted)` |
| [AUC](#ml-metrics) | Sort, count the zeros below each one |
| [Scaling](#ml-data) | Mean and deviation from the training rows only |

## Every trick
@@TRICKS Classic ML from scratch@@

## Before you say "done"
1. Did you test with an answer that you built yourself?
2. Does the loss fall?
3. Empty groups, constant columns, probabilities of 0?
4. Did you name the cost of training and of one prediction?
