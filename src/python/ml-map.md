title: Which model for which question?
lead: Before you write a model, say why you chose it. This page gives you one sentence for each.
---
## Ask these questions, from top to bottom
@choose
col: Is the answer a number? | A price, a time, a temperature.
ml-regress | Linear regression | The first model for numbers
col: Is it a class? | Spam or not, cat or dog.
ml-regress | Logistic regression | Probabilities, easy to explain
ml-cluster | Nearest neighbours | No training, good for vectors
ml-bayes | Naive Bayes | Very fast for text
tr-ai | Decision tree | Rules that people can read
col: Are there no labels? | Find groups, make it smaller.
ml-cluster | K-means | Groups around centres
ml-bayes | PCA | Fewer numbers for each row
col: Is it about quality? | Compare models fairly.
ml-metrics | Metrics | F1, AUC, regression errors
ml-data | Data | Split, scale, folds
@end

## Each model in one line
| Model | Learns | Training | One prediction | Weak point |
|---|---|---|---|---|
| Linear regression | One weight for each feature | O(steps · N · D) | O(D) | Only straight lines |
| Logistic regression | The same, as a probability | O(steps · N · D) | O(D) | Only straight borders |
| k nearest neighbours | Nothing, it keeps the data | none | O(N · D) | Slow, needs scaled features |
| Naive Bayes | Counts | O(words) | O(words · classes) | Treats words as independent |
| K-means | k centres | O(steps · N · k · D) | O(k · D) | Round groups, k must be given |
| PCA | k directions | O(N · D²) | O(k · D) | Only linear |
| Decision tree | Questions | O(D · N log N) per level | O(depth) | Learns noise if it is deep |

@trick Name the simple model first
"I would start with logistic regression. It trains in seconds and gives me a number to beat." Interviewers like this more than starting with the most complex model.
@end

## Too simple or too complex?
| You see | It means | Do this |
|---|---|---|
| Bad on training **and** test data | The model is too simple | More features, a stronger model, train longer |
| Good on training, bad on test data | It learned the noise | More data, regularization, a simpler model, stop earlier |
| Good on both, bad in production | The data is different, or there was a leak | Compare the data, check every feature for [leakage](#ml-data) |
