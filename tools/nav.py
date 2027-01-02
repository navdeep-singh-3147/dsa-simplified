"""What the sidebar shows. Each language has its own tree, so a new one can bring its own pages.
To add a language: write src/<id>/, add its tree to NAVS, and set ready to True in LANGS.
Use the same page ids in every language: the switcher then stays on the page that is open."""
LANGS=[dict(id='python',name='Python',ab='Py',ready=True),dict(id='java',name='Java',ab='Ja',ready=False),dict(id='cpp',name='C++',ab='C+',ready=False),dict(id='javascript',name='JavaScript',ab='JS',ready=False)]
# in learning order: each topic uses only what came before it
NEXT=[]
NAVS={'python':{
 'pins':[['intro','Introduction','home'],['problems','Problems','code'],['mock','Mock interview','chat']],
 'sections':[
  {'t':'First steps','p':[['how-to-solve','Solve a problem in 35 minutes'],['complexity','Big O in simple words'],['ds-map','All data structures at a glance'],['recursion','Recursion, step by step']]},
  {'t':'Python language','topics':[
    {'t':'Core Python','g':[
      ['Basics', [['py-names', 'Names, objects and copies'], ['py-func', 'Functions, arguments, closures']]],
      ['Patterns', [['py-lambda', 'lambda, map, filter, sort keys'], ['py-comp', 'Comprehensions, collections'], ['py-class', 'Classes and special methods'], ['py-errors', 'Errors, types and tests']]],
      ['Revise', [['py-drills', 'Code drills'], ['py-tricks', 'All tricks on one page']]]]},
    {'t':'Advanced Python','g':[
      ['Basics', [['pa-iter', 'Iterators'], ['pa-gen', 'Generators']]],
      ['Patterns', [['pa-itools', 'itertools and functools'], ['pa-deco', 'Decorators'], ['pa-ctx', 'Context managers'], ['pa-conc', 'Threads, processes, async'], ['pa-mem', 'Memory and speed']]],
      ['Revise', [['pa-drills', 'Code drills'], ['pa-tricks', 'All tricks on one page']]]]}]},
  {'t':'Data structures and algorithms','topics':[
    {'t':'Arrays','g':[
      ['Basics',[['array-basics','How Python lists work'],['array-tricks','Python tricks for arrays'],['sorting','Sorting algorithms'],['pattern-map','Which pattern do I use?']]],
      ['Patterns',[['hash-lookup','Hash map lookup'],['two-pointers','Two pointers'],['sliding-window','Sliding window'],['prefix-sums','Prefix sums'],['kadane','Running best (Kadane)'],['sort-first','Sort first'],['intervals','Intervals'],['in-place','In-place tricks'],['matrix','Matrix problems']]],
      ['Revise',[['drills','Code drills'],['cheat-sheet','All tricks on one page']]]]},
    {'t':'Binary search','g':[
      ['Basics',[['binary-search','The idea and two templates'],['bisect','bisect, the built-in search'],['search-map','Which search do I use?']]],
      ['Patterns',[['search-rotated','Rotated lists and peaks'],['search-answer','Search the answer'],['search-partition','Two sorted lists']]],
      ['Revise',[['bs-drills','Code drills'],['bs-tricks','All tricks on one page']]]]},
    {'t':'Strings','g':[
      ['Basics',[['string-basics','How Python strings work'],['string-tricks','Python tricks for text'],['string-map','Which pattern do I use?']]],
      ['Patterns',[['letter-counts','Count the letters'],['palindromes','Palindromes'],['string-window','Sliding window on text'],['parsing','Read text step by step'],['matching','Find a word in a text'],['text-ai','Text code for AI roles']]],
      ['Revise',[['str-drills','Code drills'],['str-tricks','All tricks on one page']]]]},
    {'t':'Linked lists','g':[
      ['Basics',[['ll-basics','How linked lists work'],['ll-map','Which pattern do I use?']]],
      ['Patterns',[['ll-reverse','Reverse a list'],['ll-fast','Slow and fast pointers'],['ll-merge','Build and merge lists'],['ll-rewire','Rewire and copy']]],
      ['Revise',[['ll-drills','Code drills'],['ll-tricks','All tricks on one page']]]]},
    {'t':'Stacks and queues','g':[
      ['Basics',[['st-basics','How stacks and queues work'],['st-map','Which pattern do I use?']]],
      ['Patterns',[['st-match','Match pairs'],['st-eval','Evaluate and decode'],['st-mono','Monotonic stack'],['st-design','Build your own']]],
      ['Revise',[['st-drills','Code drills'],['st-tricks','All tricks on one page']]]]},
    {'t':'Trees','g':[
      ['Basics', [['tr-basics', 'How trees work'], ['tr-walk', 'Pre-order, in-order, post-order'], ['tr-bfs', 'Level order traversal'], ['tr-map', 'Which pattern do I use?']]],
      ['Patterns', [['tr-dfs', 'Ask both children'], ['tr-path', 'Paths in a tree'], ['tr-views', 'Views of a tree'], ['tr-bst', 'Binary search trees'], ['tr-ops', 'Insert, delete, iterate'], ['tr-build', 'Build and save trees'], ['tr-change', 'Parents and links'], ['tr-range', 'Range queries with updates'], ['tr-ai', 'Decision trees from scratch']]],
      ['Revise', [['tr-drills', 'Code drills'], ['tr-tricks', 'All tricks on one page']]]]},
    {'t':'Heaps','g':[
      ['Basics', [['hp-basics', 'How heaps work'], ['hp-sort', 'Build a heap and heapsort'], ['hp-map', 'Which pattern do I use?']]],
      ['Patterns', [['hp-topk', 'The k best'], ['hp-merge', 'Merge many sorted lists'], ['hp-two', 'Two heaps for the middle'], ['hp-greedy', 'Most urgent first'], ['hp-beam', 'Beam search and sampling']]],
      ['Revise', [['hp-drills', 'Code drills'], ['hp-tricks', 'All tricks on one page']]]]},
    {'t':'Tries','g':[
      ['Basics', [['ti-basics', 'How tries work'], ['ti-map', 'Which pattern do I use?']]],
      ['Patterns', [['ti-prefix', 'Work with beginnings'], ['ti-search', 'Search with unknown letters'], ['ti-ai', 'Tries in language models']]],
      ['Revise', [['ti-drills', 'Code drills'], ['ti-tricks', 'All tricks on one page']]]]},
    {'t':'Graphs','g':[
      ['Basics', [['gr-basics', 'How graphs work'], ['gr-walk', 'Depth first and breadth first'], ['gr-map', 'Which pattern do I use?']]],
      ['Patterns', [['gr-grid', 'Walk over a grid'], ['gr-bfs', 'Fewest steps'], ['gr-topo', 'What comes first'], ['gr-weight', 'Ways with costs'], ['gr-short', 'More shortest ways'], ['gr-mst', 'The cheapest network'], ['gr-union', 'Union-find'], ['gr-deep', 'Weak points and strong groups'], ['gr-ai', 'Graphs in machine learning']]],
      ['Revise', [['gr-drills', 'Code drills'], ['gr-tricks', 'All tricks on one page']]]]},
    {'t':'Backtracking','g':[
      ['Basics', [['bt-basics', 'How backtracking works'], ['bt-map', 'Which pattern do I use?']]],
      ['Patterns', [['bt-choose', 'Choose some items'], ['bt-order', 'Try every order'], ['bt-build', 'Build it step by step'], ['bt-grid', 'Words and queens on a board']]],
      ['Revise', [['bt-drills', 'Code drills'], ['bt-tricks', 'All tricks on one page']]]]},
    {'t':'Greedy','g':[
      ['Basics', [['gd-basics', 'How greedy works']]],
      ['Patterns', [['gd-reach', 'How far can you get?'], ['gd-pairs', 'Match two sides'], ['gd-split', 'Cut and group']]],
      ['Revise', [['gd-drills', 'Code drills'], ['gd-tricks', 'All tricks on one page']]]]},
    {'t':'Dynamic programming','g':[
      ['Basics', [['dp-basics', 'How dynamic programming works'], ['dp-map', 'Which pattern do I use?']]],
      ['Patterns', [['dp-line', 'One line'], ['dp-pick', 'Pick items for a sum'], ['dp-knap', 'The knapsack family'], ['dp-grid', 'Ways through a grid'], ['dp-two', 'Compare two texts'], ['dp-seq', 'Sequences and states'], ['dp-stock', 'All stock problems'], ['dp-inter', 'Intervals'], ['dp-more', 'Trees and sets'], ['dp-ai', 'Dynamic programming in ML']]],
      ['Revise', [['dp-drills', 'Code drills'], ['dp-tricks', 'All tricks on one page']]]]},
    {'t':'Bits, math and random','g':[
      ['Basics', [['bi-basics', 'How bits work']]],
      ['Patterns', [['bi-xor', 'XOR puzzles'], ['bi-math', 'Small math tools'], ['bi-random', 'Random numbers in code']]],
      ['Revise', [['bi-drills', 'Code drills'], ['bi-tricks', 'All tricks on one page']]]]},
    {'t':'Design a data structure','g':[
      ['Basics', [['de-basics', 'How to design a data structure'], ['de-map', 'Which pattern do I use?']]],
      ['Patterns', [['de-cache', 'Caches LRU and LFU'], ['de-time', 'Count in a time window'], ['de-more', 'Versions and feeds'], ['de-ai', 'Design for AI systems']]],
      ['Revise', [['de-drills', 'Code drills'], ['de-tricks', 'All tricks on one page']]]]}],
   'next':NEXT},
  {'t':'AI and ML coding','topics':[
    {'t':'NumPy','g':[
      ['Basics', [['numpy', 'NumPy arrays']]],
      ['Patterns', [['np-shapes', 'Shapes and broadcasting'], ['np-loops', 'Write it without loops']]],
      ['Revise', [['np-drills', 'Code drills'], ['np-tricks', 'All tricks on one page']]]]},
    {'t':'Classic ML from scratch','g':[
      ['Basics', [['ml-basics', 'How ML coding rounds work'], ['ml-map', 'Which model do I write?']]],
      ['Patterns', [['ml-regress', 'Linear and logistic regression'], ['ml-cluster', 'Neighbours and clusters'], ['ml-bayes', 'Naive Bayes and PCA'], ['ml-metrics', 'Metrics by hand'], ['ml-data', 'Prepare and split data']]],
      ['Revise', [['ml-drills', 'Code drills'], ['ml-tricks', 'All tricks on one page']]]]},
    {'t':'Neural networks','g':[
      ['Basics', [['nn-basics', 'A network by hand'], ['nn-torch', 'PyTorch in one page']]],
      ['Patterns', [['nn-loss', 'Losses'], ['nn-optim', 'Optimizers and learning rates'], ['nn-layers', 'Layers'], ['nn-debug', 'Debug a training run']]],
      ['Revise', [['nn-drills', 'Code drills'], ['nn-tricks', 'All tricks on one page']]]]},
    {'t':'Transformers and LLMs','g':[
      ['Basics', [['lm-basics', 'The parts of a language model']]],
      ['Patterns', [['lm-attention', 'Attention'], ['lm-heads', 'Several heads'], ['lm-position', 'Positions and RoPE'], ['lm-generate', 'Choose the next token'], ['lm-cache', 'KV cache and smaller weights'], ['lm-train', 'Train and fine-tune'], ['lm-debug', 'Debug a transformer']]],
      ['Revise', [['lm-drills', 'Code drills'], ['lm-tricks', 'All tricks on one page']]]]},
    {'t':'AI tools','g':[
      ['Basics', [['practical', 'How practical coding works']]],
      ['Patterns', [['pt-search', 'Build a small search'], ['pt-reliable', 'Reliable calls'], ['pt-agent', 'Agents and tool calls'], ['pt-eval', 'Evaluate an AI system']]],
      ['Revise', [['pt-drills', 'Code drills'], ['pt-tricks', 'All tricks on one page']]]]}]}]}}
def pages(lang):
    """[(id, title, where)] in reading order."""
    n=NAVS[lang];pin={p[0]:p for p in n['pins']};o=[('intro',pin['intro'][1],'')]
    for s in n['sections']:
        o+=[(i,t,s['t']) for i,t in s.get('p',[])]
        for tp in s.get('topics',[]):o+=[(i,t,f"{tp['t']} / {g}") for g,ps in tp['g'] for i,t in ps]
    return o+[(i,p[1],'') for i,p in pin.items() if i!='intro']
