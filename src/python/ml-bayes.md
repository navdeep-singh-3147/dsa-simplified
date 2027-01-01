title: Naive Bayes and PCA
lead: Two classics with very short code. One only counts. The other finds the directions in which the data really differs.
---
## Naive Bayes: let the words vote
You get a letter with the words "money" and "winner". You have seen "money" in many bad letters and in few good ones. Each word moves your opinion a little. At the end, the side with more weight wins.

@steps
1. **Count** the texts of each class and the words in each class.
2. **Start** with the share of the class: if 90 % of all mails are fine, a new one is probably fine.
3. **Add** the logarithm of the probability of each word.
4. **Take** the class with the highest sum.
@end

@ladder naive_bayes

@dry naive_bayes

@trick Add 1 to every count
A word that never appeared in a class would have the probability 0, and log(0) is minus infinity. With `+ 1` it only becomes unlikely. Then add the number of different words below the line, so that the probabilities still add up to 1.
@end

## PCA: fewer numbers, almost the same information
Take a photo of a teapot. From the side you see the handle and the spout. From above you see only a circle. PCA finds the side from which you see the **most difference**.

```text What the SVD gives you
centred data (N, D)  =  u (N, r)  ·  s (r)  ·  vt (r, D)

vt[0]   the direction with the most variance
vt[1]   the next one, at a right angle to the first
s²      how much variance each direction holds
```

@ladder pca

@dry pca

@trick Centre first, and expect a free sign
Forgetting to subtract the mean is the classic mistake: the first direction then only points to the middle of the data. And if your result has the opposite sign of `sklearn`, both are right.
@end

```python run How many directions do I need?
import numpy as np
rng = np.random.default_rng(0)
hidden = rng.normal(size=(500, 2)) * [5, 2]                  # the data really has 2 directions
x = hidden @ rng.normal(size=(2, 10)) + 0.1 * rng.normal(size=(500, 10))
s = np.linalg.svd(x - x.mean(0), compute_uv=False)
share = np.cumsum(s ** 2) / (s ** 2).sum()
print(share[:4].round(4))
print("directions for 95 %:", int(np.searchsorted(share, 0.95)) + 1)
```

## Where you meet them
- **Naive Bayes** as a first baseline for text, and to filter huge data sets cheaply before a better model looks at them.
- **PCA** to make vectors shorter for search, or to draw them in two dimensions.
- **SVD** is also the idea behind [LoRA](#lm-train): a large matrix written as the product of two thin ones.

## Common mistakes
- **Multiplying probabilities** of hundreds of words: the result is 0. Add logarithms.
- **No smoothing.**
- **PCA on columns with different units** without scaling.
- **Fitting PCA on training and test data together.** That is a [leak](#ml-data).

## Practise
{{naive_bayes}} {{pca}}
