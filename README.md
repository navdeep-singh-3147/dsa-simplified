# Coding interview docs

Data structures, algorithms and practical coding for AI and ML interviews. The topics follow the order of learning; `tools/nav.py` lists the ones that are ready and the ones that come next.

- `src/<language>/*.md` are the pages. `src/<language>/problems.txt` holds the problems, tests and solutions.
- `src/<language>/runs.txt` holds the dry run of the best solution for every problem. The build fails if one is missing or shows other code.
- `src/<language>/approaches.txt` holds brute force, better and best for each problem, and `drills.txt` the code drills. The build tests all of them.
- `src/<language>/topics/*.txt` holds everything about the problems of one topic in one file, from linked lists on: task, tests, solutions, dry run and drills.
- `tools/nav.py` is the sidebar: languages, topics and page order.
- `python3 tools/build.py` builds `pages/<language>/` and `index.html`. It runs every example, records every dry run and checks every solution. It needs `markdown` and `numpy`. The builder handles Python only: a second language needs its own way to run examples.
- To read it locally: `python3 -m http.server`, then open `http://localhost:8000`.
- The editor loads Pyodide 0.27.7 from jsDelivr on the first run.
