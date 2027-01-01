"""Turns tools/base.html (the shared docs shell) into index.html for this site."""
import re,json,pathlib
from nav import NAVS,LANGS
import helpers
H=pathlib.Path(__file__).resolve().parent;s=(H/'base.html').read_text()
def sub(a,b,n=1):
    global s
    assert a in s,a[:80];s=s.replace(a,b) if n==0 else s.replace(a,b,n)
s=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="claude:search" content="A documentation site that teaches data structures and algorithms in Python (arrays, binary search, strings, linked lists, stacks, trees, heaps, graphs, greedy, dynamic programming, bit tricks, random sampling) for coding interviews in AI and ML roles. Pages explain lists, text, Big O, two pointers, sliding window, prefix sums, matrices in simple words. Two topics teach Python itself: closures, lambda, map, classes, iterators, generators, decorators, context managers, async and the GIL. It also covers AI and ML coding from scratch with NumPy: regression, k-means, metrics, backpropagation, Adam, transformers, attention, KV cache, sampling, RAG search, agents and evaluation. Dry runs step through real code line by line, and a problem set has an editor that runs Python against tests. Also a LeetCode-style practice site or DSA course.">',s,count=1)
sub('GenAI system design docs','Coding interview docs',0);sub('GenAI system design <span>docs</span>','Coding interview <span>docs</span>')
s=re.sub(r'<link rel="icon"[^>]*>','''<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2064%2064%27%3E%3Crect%20width%3D%2764%27%20height%3D%2764%27%20rx%3D%2714%27%20fill%3D%27%23C15F3C%27/%3E%3Cg%20fill%3D%27none%27%20stroke%3D%27%23FAF9F5%27%20stroke-width%3D%274%27%3E%3Cpath%20d%3D%27M10%2024H54V42H10ZM24.7%2024V42M39.3%2024V42%27/%3E%3C/g%3E%3C/svg%3E">''',s)
sub("gsd-","pcd-",0)
a=s.index("const NAV=[");b=s.index("const chev=",a);s=s[:a]+'const LANGS='+json.dumps(LANGS)+',NAVS='+json.dumps(NAVS,ensure_ascii=False)+';\n'+s[b:]
a=s.index("{let part='',o='';");b=s.index("$('nav').innerHTML=o}",a)+len("$('nav').innerHTML=o}");s=s[:a]+(H/'sidebar.js').read_text()+s[b:]
sub("fetch('pages/heads.json')","fetch(`pages/${LANG}/heads.json`)");sub("fetch('pages/'+id+'.html')","fetch(`pages/${LANG}/${id}.html`)")
sub("route=async()=>{let id=location.hash.slice(1);","route=async()=>{let id=location.hash.slice(1);id=ALIAS[id]||id;const lg=LANG;")
sub("if(!cache[id]){","if(!cache[id]){")
sub("$('crumbs').textContent=p.g+' / '+p.t","$('crumbs').textContent=(p.g?p.g+' / ':'')+p.t")
sub("<nav class=\"pn\"","${markBtn(id)}<nav class=\"pn\"")
s=re.sub(r'<div id="hits">',lambda m:m[0],s)
sub('<input class="search"','<div class="lang" id="lang"></div><input class="search"')
a=s.index('/* ================= maths helpers');b=s.index("['ivUI',()=>",a);s=s[:a]+(H/'widgets.js').read_text()+(H/'app.js').read_text()+'const SIMS=[\n'+s[b:]
a=s.index("['lvUI',()=>");b=s.index('\n];',a);s=s[:a]+"['labUI',labUI],['pickUI',pickUI],['growUI',growUI],['drillUI',drillUI]"+s[b:]
sub("enhance(art);SIMS.forEach","enhance(art);heat(art);ladders(art);traces(art);SIMS.forEach")
sub("cache[id]=await r.text()}","cache[id]=await r.text()}\nconst now=location.hash.slice(1);if(lg!==LANG)return;if((ALIAS[now]||now)!==id&&PAGES.some(p=>p.id===now))return; /* a newer page was opened meanwhile */")
sub("route();\n}\n</script>","document.addEventListener('click',e=>{const a=e.target.closest('a[data-lab]');if(a){store.set('pcd-open',a.dataset.lab);if(location.hash==='#problems')route();return}const n=e.target.closest('#nav a');if(n&&n.getAttribute('href')===location.hash&&document.body.classList.contains('app'))route()});\nroute();\n}\n</script>")
s=re.sub(r'\.part\{margin.*?(?=@media|</style>)','',s,count=1,flags=re.S)
s=s.replace('</body>','<style>'+(H/'widgets.css').read_text()+(H/'sidebar.css').read_text()+(H/'app.css').read_text()+'</style>\n</body>')
sub("pre.dataset.file||lang)}</span><button type=\"button\">Copy</button>`","pre.dataset.file||lang)}</span>${lang==='out'?'':'<button type=\"button\">Copy</button>'}`")
sub("pre.prepend(h);h.querySelector('button').","pre.prepend(h);if(lang!=='out')h.querySelector('button').")
sub("art.querySelectorAll('pre').forEach(pre=>{","art.querySelectorAll('pre').forEach(pre=>{if(pre.closest('.lad,.w'))return;")
sub("(art.textContent.match(","(art.innerText.match(")
sub("$('crumbs').textContent=","document.body.classList.toggle('app',/^(problems|mock|drills)$/.test(id));document.body.classList.remove('work','talk');$('crumbs').textContent=")
a=s.index("['ivUI',()=>");b=s.index("['labUI',labUI]",a);s=s[:a]+"['mockUI',mockUI],"+s[b:]
sub("cache[id]","cache[lg+id]",0);sub("fetch(`pages/${LANG}/${id}.html`)","fetch(`pages/${lg}/${id}.html`)")
s=s.replace('__PYHELP__',helpers.BASE+helpers.NODES).replace('__PYBASE__',json.dumps(helpers.BASE)).replace('__PYNODES__',json.dumps(helpers.NODES))
assert not any(x in helpers.BASE+helpers.NODES for x in('`','${',chr(92),chr(39)*3))
(H.parent/'index.html').write_text(s)
