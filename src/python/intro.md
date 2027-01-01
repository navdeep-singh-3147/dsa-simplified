title: Coding in Python, for AI and ML interviews
lead: Learn data structures and algorithms topic by topic: the patterns, the tricks and the code that AI teams ask for, until you can solve a new problem in 35 minutes.
---
## What this site gives you
A coding problem looks new every time, but the solutions repeat. This site teaches the few ideas behind them, in simple words, with code that you can watch line by line.

You do not need to become a competitive programmer. The goal is smaller and clearer:

- **Recognise the pattern** in about two minutes.
- **Write clean Python** without looking anything up.
- **Explain it aloud**: the idea, the time, the space, and what could break.

Contest problems and algorithms that almost nobody asks for are left out on purpose.

## What AI and ML interviews ask
There are two kinds of coding round, and often some questions about Python itself. The same ideas appear in all of them.

| Round | Example | Where to prepare |
|---|---|---|
| **Classic problem** | Find the subarrays that add up to k | The topics in the sidebar, from top to bottom. Each one has a page "Which pattern do I use?" |
| **Questions about Python** | "Write a decorator", "What does this print?", "What is the GIL?" | [Core Python](#py-names) and [Advanced Python](#pa-iter) |
| **Practical or ML coding** | Write multi-head attention, or find the bugs in a training loop | The section **AI and ML coding** in the sidebar: [NumPy](#numpy), [classic ML](#ml-basics), [neural networks](#nn-basics), [transformers](#lm-basics), [AI tools](#practical) |

Reported examples of the second kind include cosine similarity in NumPy at Amazon and "top k most similar documents" in an applied scientist interview (see the references). For the first kind, public lists of frequent questions keep naming the same problems: Two Sum, Subarray Sum Equals K, Product of Array Except Self, Maximum Subarray and Merge Intervals. All of them are here.

@note How sure is this?
These lists are made from candidates' reports, so they show what is common and not what you will get. The labels "Must do" and "Extra" are my choice, based on those lists and on what fits AI and ML roles.
@end

## How the pages fit together
@pic loop

The third step matters most. Reading a solution feels like knowing it, but the interview tests writing.

**A dry run** means that you play the computer: you follow the code with a small input and write down every variable after each step. The dry runs on this site come from the real code, recorded while it ran.

## The plan: 23 weeks, 4 to 6 hours a week
Follow the sidebar from top to bottom. Each topic uses only what came before it. With more hours a day, you can do two weeks in one.

| Week | Learn | Solve |
|---|---|---|
| **1** | The [method](#how-to-solve), [Big O](#complexity), [core Python](#py-names) | Write Your Own deepcopy, Rank, Flatten a Config, Vector, Five Traps |
| **2** | [Advanced Python](#pa-iter) | Windows over a Stream, Peekable, Cache Decorator, Decorator with Arguments |
| **3** | [Lists](#array-basics), [hash map](#hash-lookup) | Two Sum, Contains Duplicate, Longest Consecutive, Top K Frequent |
| **4** | [Two pointers](#two-pointers), [sliding window](#sliding-window) | Two Sum sorted, Container, Move Zeroes, Merge Sorted, 3Sum, Minimum Size Subarray, Longest Ones, Window Maximum |
| **5** | [Prefix sums](#prefix-sums), [running best](#kadane), [recursion](#recursion), [sorting](#sorting) | Subarray Sum K, Product Except Self, Maximum Subarray, Best Time to Buy, Write a sort, Kth Largest |
| **6** | [Sort first](#sort-first), [intervals](#intervals), [in-place tricks](#in-place), [matrix](#matrix) | Merge Intervals, Insert Interval, Meeting Rooms, Rotate Array, Rotate Image, Spiral |
| **7** | [Binary search](#binary-search) | Binary Search, First and Last, Rotated Search, Koko, Ship Packages, Weighted Pick, Time Map, Median of Two Sorted Arrays |
| **8** | [Strings](#string-basics) | Group Anagrams, Longest Palindrome, Longest Without Repeat, Minimum Window, atoi, Encode and Decode |
| **9** | [Linked lists](#ll-basics) | Reverse, Middle, Cycle, Remove Nth, Merge Two Lists, Add Two Numbers, Copy with Random Pointer |
| **10** | [Stacks and queues](#st-basics) | Valid Parentheses, Min Stack, Decode String, RPN, Daily Temperatures, Queue with Stacks |
| **11** | [Trees](#tr-basics): the [three orders](#tr-walk), depth first, level by level | Pre-order, In-order, Post-order, Maximum Depth, Invert, Diameter, Level Order, Zigzag, Right Side View |
| **12** | [Trees](#tr-bst): search trees, build, change | Validate BST, Kth Smallest, Delete a Node, BST Iterator, Common Ancestor, Serialize |
| **13** | [Heaps](#hp-basics) and [tries](#ti-basics) | Kth Largest in a Stream, Closest Points, Merge K Lists, Median of a Stream, Trie, Suggestions |
| **14** | [Graphs](#gr-basics): [walks](#gr-walk), grids, fewest steps, order | Islands, Clone Graph, Rotting Oranges, Course Schedule |
| **15** | [Graphs](#gr-weight): costs, networks, union-find | Network Delay, Connect All Points, Components, Accounts Merge |
| **16** | [Backtracking](#bt-basics), [greedy](#gd-basics) | Subsets, Permutations, Combination Sum, Word Search, Jump Game II, Gas Station, Partition Labels |
| **17** | [Dynamic programming](#dp-basics): one line, picking items | Climbing Stairs, House Robber, Word Break, Coin Change, Knapsack, Partition |
| **18** | [Dynamic programming](#dp-grid): grids, two texts, sequences | Unique Paths, Minimum Path Sum, LCS, Edit Distance, LIS |
| **19** | [Bits, math and random](#bi-basics), [design](#de-basics) | Single Number, Fast Power, Count Primes, Sample from a Stream, Shuffle, LRU Cache, Random Set, Rate Limiter |
| **20** | [NumPy](#numpy), [classic ML](#ml-basics) | Top K Documents, Softmax, K-means, Logistic Regression, AUC, PCA |
| **21** | [Neural networks](#nn-basics), [PyTorch](#nn-torch) | Cross-Entropy, Backpropagation, Adam, Convolution, Fix a Training |
| **22** | [Transformers and LLMs](#lm-basics) | Attention, Multi-Head, KV Cache, Sampling, Fix a Transformer |
| **23** | [AI tools](#practical), [mock interview](#mock) | Chunks, BM25, Retry, Agent Loop, Tool Calls, Cohen's Kappa |

@note You use Python every day?
Do not read weeks 1 and 2 from the beginning. Do the [drills for core](#py-drills) and [advanced Python](#pa-drills) first, and read only the pages behind the ones you get wrong.
@end

@note Is your interview for an LLM or ML role?
Do weeks 20 to 23 earlier, for example after week 12, and come back to the other topics later. They need almost nothing from trees, graphs or dynamic programming.
@end

### Only four weeks left?
Do only the "Must do" problems, and skip the parts called "Go deeper". Take the topics in this order of value for AI and ML roles:

1. Hash map, two pointers, sliding window, and [NumPy](#numpy).
2. [Decorators](#pa-deco), [generators](#pa-gen) and the [five Python traps](#py-names).
3. The twelve tasks under ["Do these first"](#ml-basics) of the AI and ML section. They cover most reported ML coding rounds.
4. Strings, binary search, stacks, and [random numbers in code](#bi-random).
5. Trees, heaps, graphs.
6. Dynamic programming (the first two lessons), LRU Cache, and [AI tools](#practical).

### Pages for AI and ML roles
The section **AI and ML coding** holds five topics with @@N ml@@ problems from the whole site. Before that, most classic topics also have one page with code that AI teams ask for:

| Page | You write |
|---|---|
| [Text code](#text-ai) | BPE, WordPiece, stop words in a stream |
| [Close a cut-off JSON](#st-match) | A repair for streamed model answers |
| [Decision tree](#tr-ai) | Gini, the best split, a small tree |
| [Beam search and sampling](#hp-beam) | Beam search, top-k, top-p |
| [Constrained decoding](#ti-ai) | Allow only valid answers |
| [Backpropagation](#gr-ai) | A tiny autograd, PageRank |
| [Viterbi and word error rate](#dp-ai) | Hidden states, WER, ROUGE-L |
| [Semantic cache](#de-ai) | A cache by meaning, cutting a chat, batches |

On the first pass, read each pattern up to its worked examples. The parts called "Go deeper" are for the second pass, or for companies that ask harder questions. [All data structures at a glance](#ds-map) is your map of the whole field: read it once now, and again before each new topic.

End every week with 30 minutes of repeating: open the [problem set](#problems), press **Hide patterns**, then **Random problem**. At the end of the plan, do the [mock interview](#mock).

@tip When you are stuck
Set a limit of 15 minutes. Then open one hint, and try for 5 more minutes. If you still cannot do it, read the solution, close it, and write it from memory. Mark it and repeat it tomorrow. Sitting on one problem for two hours teaches very little.
@end

## Where should you start?
@steps
1. **You are new to Python lists or Big O.** Start with [How Python lists work](#array-basics).
2. **You use Python every day but have not solved such problems.** Start with [the 35-minute method](#how-to-solve), then [hash map lookup](#hash-lookup).
3. **You have an interview this week.** Read the page "All tricks on one page" of each topic, solve must-do problems, and do the [mock interview](#mock).
@end

## References
@refs
1. [AI engineer interview playbook](https://dev.to/truongpx396/the-ai-engineer-interview-playbook-45pb). A summary of public candidate reports. It lists an Amazon GenAI loop with a practical ML coding task on cosine similarity in NumPy.
2. [Applied scientist interview questions, Glassdoor](https://static.glassdoor.it/Interview/applied-scientist-interview-questions-SRCH_KO0,17_IP96.htm). Holds the "top k most similar documents" question.
3. [25 array problems to revise before interviews](https://leetcode.com/discuss/post/7452139/25-array-problems-to-revise-before-inter-8l98/). A candidate's list with companies.
4. [Top 50 most asked problems by company](https://www.techinterview.org/post/3233474385/coding-interview-top-50-most-asked-problems-by-company-google-amazon-meta-apple-microsoft-blind-75-neetcode-150/). Names Merge Intervals, Product of Array Except Self and Subarray Sum Equals K.
@end
