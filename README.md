# DSA Simplified

Data structures, algorithms and machine learning code in Python, for **AI and ML interviews**. Every problem goes from brute force to the best solution in simple words, with code you can watch line by line.

**Read it:** https://navdeep-singh-3147.github.io/dsa-simplified/

## What's inside

| Topic | What it covers | Code for AI and ML roles |
|---|---|---|
| First steps | A method for 35 minutes, Big O, a map of all data structures, recursion | |
| Core Python | Names and copies, arguments, closures, `lambda`, `map`, sort keys, collections, classes, errors, type hints, tests | |
| Advanced Python | Iterators, generators, `itertools`, decorators, context managers, threads, processes, async, memory | Batches from a stream, retry and cache decorators |
| Arrays | Hash map, two pointers, sliding window, prefix sums, intervals, matrix, sorting | |
| Binary search | Two templates, `bisect`, rotated lists, search the answer | |
| Strings | Counting, palindromes, windows, parsing, matching | BPE, WordPiece, stop text in a stream |
| Linked lists | Reverse, slow and fast pointers, merge, rewire, copy | |
| Stacks and queues | Matching pairs, decoding, monotonic stack | Repair a cut-off JSON answer |
| Trees | Pre-order, in-order and post-order (recursive, with a stack, without memory), level by level, views, paths, search trees, insert and delete, building, range queries | Decision tree from scratch |
| Heaps | Heapsort, the k best, merging, median, scheduling | Beam search, top-k and top-p |
| Tries | Beginnings of words, suggestions, unknown letters | Constrained decoding |
| Graphs | Depth first and breadth first, grids, order, Dijkstra, Bellman-Ford, Floyd-Warshall, spanning trees, union-find, bridges, strong parts | Backpropagation, PageRank |
| Backtracking | Subsets, orders, valid texts, boards | Grid search with a limit |
| Greedy | When it is right, reach, matching, cutting into parts | |
| Dynamic programming | One line, knapsack, grids, two texts, intervals, stocks, trees and sets | Viterbi, word error rate, ROUGE-L |
| Bits, math and random | Bit tricks, XOR puzzles, primes, fast powers, big numbers | Fair samples, shuffle, stable data splits, binary embeddings |
| Design a data structure | LRU, LFU, rate limiter, snapshots, feed, browser history, file system | Semantic cache, request batching |

### AI and ML coding

Written from scratch with NumPy. Most of it was compared with PyTorch and scikit-learn.

| Topic | What you write |
|---|---|
| NumPy | Cosine search, softmax, distances, broadcasting, non-maximum suppression |
| Classic ML from scratch | Linear and logistic regression, k-means, nearest neighbours, Naive Bayes, PCA, AUC, F1, folds |
| Neural networks | Backpropagation, cross-entropy, Adam, layer norm, convolution, schedules, a training with five bugs |
| Transformers and LLMs | Attention, multi-head and grouped queries, RoPE, KV cache, sampling, LoRA, DPO, 8-bit weights, a transformer with five bugs |
| AI tools | Chunks, BM25, MMR, rank fusion, retry, agent loop, tool calls, Cohen's kappa |

Each topic ends with code drills and a page with all its tricks.

- **349 problems:** 147 "Must do", 150 "Extra" and 52 for AI and ML. Each one has hints, tests, solutions in stages with time and space worked out, and the questions an interviewer asks in between.
- **Dry runs** of every best solution, recorded from the real code. They draw the lists, trees, heaps, tries and graphs as they change, and show the shape of every array.
- **An editor in the page** that runs your Python against the tests.
- **308 drills:** predict the output, fix the bug, fill the gap, name the cost.
- **Mock interviews** for any problem.

## Where to start

- **New to this:** open the Introduction and follow the 23-week plan. The sidebar is in learning order, and each topic uses only what came before it.
- **About four weeks left:** the Introduction has a shorter order with only the "Must do" problems.
- **An ML or LLM coding round:** open *Classic ML from scratch*, "The ML coding round". It lists the twelve tasks to do first.
- **Interview this week:** read the page "All tricks on one page" of each topic, then do a mock interview.

## Run it locally

The pages are separate files, so opening `index.html` with a double click does not work. Start a small server:

```bash
git clone https://github.com/navdeep-singh-3147/dsa-simplified.git
cd dsa-simplified
python3 -m http.server 8000   # then open http://localhost:8000
```

The editor downloads Python for the browser (Pyodide) from jsDelivr the first time you press Run, so it needs an internet connection. Your code and progress stay in your browser.

## Layout

```text
index.html                the site: sidebar, routing, editor, dry runs
pages/python/             built pages and data served by the site
src/python/*.md           lessons
src/python/topics/*.txt   problems and drills from linked lists on, one file for each topic (`ex.txt` adds problems to several topics)
src/python/*.txt          problems, solutions, dry runs and drills of arrays, binary search and strings
tools/build.py            builds and tests everything
tools/nav.py              sidebar: languages, topics and page order
tools/names.py            other names for the search (LeetCode titles, short names)
```

## Change a page

Edit a file in `src/`, then rebuild:

```bash
pip install markdown numpy torch
python3 tools/build.py
```

The build runs every example, records every dry run, and tests every solution and drill. It stops if a solution fails its tests, or if a problem has no dry run.

The site is ready for more languages in the menu, but only Python is written so far.

## Corrections

Found a mistake? Open an issue with the name of the page or problem and the line that looks wrong.

## Credits

Written with the help of Claude. Problem numbers and names refer to LeetCode; the explanations, code and tests here are written for this site.
