"""Hand-drawn diagrams for the lessons, as HTML and SVG. In a page: @pic name"""
def svg(w,h,b,label):return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="max-width:{w}px"><defs><marker id="arr" viewBox="0 0 8 8" refX="6.5" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1L6.5 4L1 7" class="pa"/></marker></defs>{b}</svg>'
def box(x,y,t,w=36,h=32,c=''):return f'<rect class="pb {c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/><text class="pt" x="{x+w/2}" y="{y+h/2+4.5}">{t}</text>'
def dot(x,y,t,c='',r=17):return f'<circle class="pb {c}" cx="{x}" cy="{y}" r="{r}"/><text class="pt" x="{x}" y="{y+4.5}">{t}</text>'
def ln(x1,y1,x2,y2,a=0):return f'<path class="pl0" d="M{x1} {y1}L{x2} {y2}"{" marker-end=" + chr(34) + "url(#arr)" + chr(34) if a else ""}/>'
def sm(x,y,t,an='middle'):return f'<text class="ps" x="{x}" y="{y}" text-anchor="{an}">{t}</text>'
def edge(a,b,r=17,ar=0):
    (x1,y1),(x2,y2)=a,b;d=((x2-x1)**2+(y2-y1)**2)**.5;ux,uy=(x2-x1)/d,(y2-y1)/d;e=r+(3 if ar else 0)
    return ln(round(x1+ux*r,1),round(y1+uy*r,1),round(x2-ux*e,1),round(y2-uy*e,1),ar)
def tree(P,E,H=(),r=17):return ''.join(edge(P[a][:2],P[b][:2],r) for a,b in E)+''.join(dot(x,y,t,'hi' if k in H else '',r) for k,(x,y,t) in P.items())
S={}
S['list']=svg(250,84,''.join(box(20+i*42,24,v,42,34,'hi' if i==2 else '')+sm(41+i*42,76,i) for i,v in enumerate((7,3,9,4,1)))+sm(125,15,'a[2] in one step'),'Five boxes in a row, numbered 0 to 4')
S['dict']=svg(250,112,box(6,38,'"pen"',58,32)+ln(68,54,106,54,1)+sm(87,46,'hash')+''.join(box(112,6+i*26,('','4','','1')[i],44,26,'hi' if i==1 else '')+sm(166,23+i*26,('','pen','','book')[i],'start') for i in range(4)),'A key goes through a hash to one place of a table')
S['stack']=svg(250,118,''.join(box(50,84-i*28,'([{'[i],58,28,'hi' if i==2 else '') for i in range(3))+ln(150,42,113,42,1)+sm(156,38,'add here,','start')+sm(156,53,'take here','start'),'Three plates on top of each other. Only the top one is used')
S['queue']=svg(250,84,''.join(box(56+i*46,26,'ABC'[i],46,32,'hi' if i==0 else '') for i in range(3))+ln(52,42,14,42,1)+ln(236,42,199,42,1)+sm(30,30,'out')+sm(220,30,'in')+sm(125,76,'A came first, so A leaves first'),'A row of three. New items enter on the right and leave on the left')
S['heap']=svg(250,124,tree({'a':(125,20,1),'b':(76,62,3),'c':(174,62,2),'d':(48,104,7),'e':(104,104,4),'f':(148,104,5)},['ab','ac','bd','be','cf'],'a')+sm(156,18,'smallest on top','start'),'A tree in which every parent is smaller than its children')
S['linked']=svg(250,72,''.join(box(8+i*62,20,i+1,38,32,'hi' if i==0 else '')+ln(48+i*62,36,67+i*62,36,1) for i in range(3))+sm(212,41,'None')+sm(27,66,'head'),'Three nodes. Each one points to the next')
S['tree']=svg(250,124,tree({'a':(125,20,8),'b':(72,62,3),'c':(178,62,10),'d':(44,104,1),'e':(100,104,6),'f':(206,104,14)},['ab','ac','bd','be','cf'],'a')+sm(40,40,'smaller')+sm(212,40,'larger'),'A binary search tree with 8 at the root')
S['trie']=svg(250,134,(lambda P:''.join(edge(P[a][:2],P[b][:2],13) for a,b in('rt','to','ok','op','ke','en'))+''.join(dot(x,y,t,'hi' if k in 'pn' else '',13) for k,(x,y,t) in P.items()))({'r':(34,24,''),'t':(74,24,'t'),'o':(114,24,'o'),'k':(146,56,'k'),'p':(158,14,'p'),'e':(186,70,'e'),'n':(226,84,'n')})+sm(180,18,'top','start')+sm(226,114,'token'),'Letters as a tree. top and token share t and o')
G={'a':(40,34,'D'),'b':(112,16,'M'),'c':(100,88,'U'),'d':(178,92,'P'),'e':(210,34,'L')}
S['graph']=svg(250,116,''.join(edge(G[a][:2],G[b][:2],16,1) for a,b in('ab','ac','be','cd','de'))+''.join(dot(x,y,t,'hi' if k in 'abe' else '',16) for k,(x,y,t) in G.items()),'Five cities with one-way links between them')
S['union']=svg(250,104,tree({'a':(70,22,'c'),'b':(42,72,'a'),'c':(98,72,'b'),'d':(192,46,'d')},['ba','ca'],'a')+sm(70,103,'one group')+sm(192,84,'another group'),'Two groups. a and b point to c')
def choose(body):
    """col: title | hint   then lines: page | name | description"""
    rows=[]
    for l in body.strip().split('\n'):
        if l.startswith('col: '):q,h=l[5:].split(' | ');rows.append([f'k{len(rows)%4}',q,h,[]])
        else:i,n,d=[x.strip() for x in l.split(' | ')];rows[-1][3].append((to(i),n,d))
    return opts(rows)
def parts(x):
    o=[y.strip() for y in x.split(' | ')];hi=set();cap=''
    for y in o[1:]:
        if y.startswith('hi='):hi=set(y[3:].split())
        else:cap=y
    return o[0],hi,cap
fig=lambda s,cap:f'<figure class="dg">{s}'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
def tree_fig(x):
    """@tree 8 3 10 . 6 | hi=3 | caption     level by level, a dot for a missing child"""
    v,hi,cap=parts(x);v=v.split();ch={};lev=[0];i=1
    for n in lev:
        ch[n]=[]
        for _ in(0,1):
            if i<len(v) and v[i]!='.':ch[n].append(i);lev.append(i)
            else:ch[n].append(None)
            i+=1
    P={};k=[0]
    def go(n,d):
        if ch[n][0]:go(ch[n][0],d+1)
        P[n]=(30+k[0]*44,24+d*54,v[n]);k[0]+=1
        if ch[n][1]:go(ch[n][1],d+1)
    go(0,0);E=[(a,c) for a in ch for c in ch[a] if c]
    b=tree(P,E,{n for n in P if v[n] in hi},18);w=max(p[0] for p in P.values())+30;h=max(p[1] for p in P.values())+24
    return fig(svg(w,h,b,'A tree with the values '+' '.join(x for x in v if x!='.')),cap)
def chain_fig(x):
    """@chain 1 2 3 None | hi=2 | caption"""
    v,hi,cap=parts(x);v=v.split();b='';X=8
    for i,c in enumerate(v):
        last=i==len(v)-1
        if c in('None','...'):b+=sm(X+4,41,c,'start');X+=44
        else:b+=box(X,20,c,42,32,'hi' if c in hi else '');X+=42
        if not last:b+=ln(X+3,36,X+25,36,1);X+=30
    return fig(svg(X+8,66,b,'A linked list: '+' to '.join(v)),cap)
def graph_fig(head,body):
    """@graph caption | hi=A     lines: node NAME x y   and   edge A B [text] [->]"""
    o=[y.strip() for y in head.split(' | ')];hi=set();cap=o[0]
    for y in o[1:]:
        if y.startswith('hi='):hi=set(y[3:].split())
    P={};E=''
    for l in body.strip().split('\n'):
        q=l.split()
        if q[0]=='node':P[q[1]]=(int(q[2]),int(q[3]),q[1])
        else:
            a,c=P[q[1]],P[q[2]];ar='->' in q;t=[z for z in q[3:] if z!='->'];E+=edge(a[:2],c[:2],19,int(ar))
            if t:
                mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2;dx,dy=c[0]-a[0],c[1]-a[1];L=(dx*dx+dy*dy)**.5;E+=sm(round(mx-dy/L*11,1),round(my+dx/L*11+4,1) if dx<=0 else round(my-dx/L*11+4,1),' '.join(t))
    b=E+''.join(dot(x,y,t,'hi' if t in hi else '',19) for x,y,t in P.values());w=max(p[0] for p in P.values())+32;h=max(p[1] for p in P.values())+30
    return fig(svg(w,h,b,'A graph with the nodes '+' '.join(P)),cap)
def card(pic,fast,slow,clues):
    return f'<figure class="ds"><div class="ds-p">{S[pic]}</div><dl><dt>Fast</dt><dd>{fast}</dd><dt>Slow</dt><dd>{slow}</dd><dt>Clues in the question</dt><dd class="cl0">'+''.join(f'<span>{c.strip()}</span>' for c in clues.split(','))+'</dd></dl></figure>'
def opts(rows):
    return '<figure class="chz">'+''.join(f'<section class="{c}"><div class="ch-q"><b>{q}</b><span>{h}</span></div><ul>'+''.join(f'<li><{t}><b>{n}</b><span>{d}</span></{t.split()[0]}></li>' for t,n,d in O)+'</ul></section>' for c,q,h,O in rows)+'</figure>'
jump=lambda n:f'button type="button" data-h="{n}"'
to=lambda i:f'a href="#{i}"'
def cells(*g):return '<div class="mg">'+''.join('<span>'+''.join(f'<i>{x}</i>' for x in a)+'</span>' for a in g)+'</div>'
PIC={
'ds-chooser':opts([
 ('k0','Find something','You ask "where is it?" or "is it there?"',[(jump('List'),'List','You know the position'),(jump('Dict and set'),'Dict, set','You know the value or a key'),(jump('Trie'),'Trie','You know how the word begins')]),
 ('k1','Take items out in order','You ask "which one is next?"',[(jump('Stack'),'Stack','The newest first'),(jump('Queue'),'Queue','The oldest first'),(jump('Heap'),'Heap','The smallest first')]),
 ('k2','Follow connections','You ask "what belongs to it?"',[(jump('Linked list'),'Linked list','Each item has one next'),(jump('Tree'),'Tree','Each item has children'),(jump('Graph'),'Graph','Anything can be linked'),(jump('Union-find'),'Union-find','Only: same group or not?')])]),
'pattern-chooser':opts([
 ('k0','Do you look for a pair or a value?','The elements do not have to be neighbours.',[(to('hash-lookup'),'Hash map','Not sorted. Look up target − x'),(to('two-pointers'),'Two pointers','Sorted, or you may sort'),(to('binary-search'),'Binary search','Sorted, and O(log n) is asked')]),
 ('k1','Is it about a subarray?','Neighbours without gaps.',[(to('sliding-window'),'Sliding window','Longest, shortest or size k'),(to('prefix-sums'),'Prefix sums','Exact sum, or negative numbers'),(to('kadane'),'Running best','Largest sum or best profit')]),
 ('k2','Do you rearrange the list itself?','Move, remove or rotate, with O(1) space.',[(to('in-place'),'In-place tricks','Read and write, reversals, swaps')]),
 ('k3','Are there ranges or a grid?','Pairs of start and end, or rows and columns.',[(to('intervals'),'Intervals','Join, keep or count ranges'),(to('sort-first'),'Sort first','The order removes work'),(to('matrix'),'Matrix','Rotate, spiral, neighbours')])]),
'search-chooser':opts([
 ('k0','Is there a sorted list?','You look for a value or for its place.',[(to('binary-search'),'Exact value','Template 1: found or not'),(to('binary-search'),'First or last position','Template 2: find the first yes'),(to('bisect'),'bisect','The same, built into Python')]),
 ('k1','Is the list almost sorted?','It was rotated, or it rises and falls.',[(to('search-rotated'),'Rotated list','First find the sorted half'),(to('search-rotated'),'Smallest number','Compare with the right end'),(to('search-rotated'),'Peak','Walk uphill')]),
 ('k2','Is there no list, only a limit?','"Smallest that is enough", "largest that is allowed".',[(to('search-answer'),'Search the answer','Write a check, find the border')]),
 ('k3','Are there several sorted lists?','Two lists, or a grid with sorted rows.',[(to('search-partition'),'Search the cut','Median of two lists'),(to('search-partition'),'Search the value','k-th smallest in a grid'),(to('matrix'),'One long list','Each row starts after the last')])]),
'string-chooser':opts([
 ('k0','Does only the number of letters matter?','The order of the letters is not important.',[(to('letter-counts'),'Count the letters','Anagrams, first unique letter')]),
 ('k1','Is it about a piece without gaps?','"Longest", "shortest" or "contains".',[(to('string-window'),'Sliding window','Longest or shortest piece with a rule'),(to('palindromes'),'Grow from the middle','The piece reads the same backwards')]),
 ('k2','Do you compare both ends?','First with last, second with second to last.',[(to('palindromes'),'Two pointers','Is it a palindrome?')]),
 ('k3','Do you read or build text?','From left to right, one character after the other.',[(to('parsing'),'Read step by step','Numbers, words, runs of letters'),(to('matching'),'Find a word','Search a word in a long text'),(to('text-ai'),'Text for AI','Tokenizer, stop words')])]),
'cut':'<figure class="dg">'+svg(520,150,sm(12,52,'a','start')+sm(12,108,'b','start')+''.join(box(40+i*44,32,v,44,32,'hi' if i<2 else '') for i,v in enumerate((1,3,8)))+''.join(box(40+i*44,88,v,44,32,'hi' if i<2 else '') for i,v in enumerate((2,4,6,9)))+'<path class="pl0" style="stroke:var(--cA);stroke-width:2" d="M128 18V136"/>'+sm(84,18,'left half')+sm(200,18,'right half')+sm(290,52,'i = 2: two numbers from a','start')+sm(290,108,'j = 2: two numbers from b','start'),'Two sorted lists with one cut')+'<figcaption>A correct cut: every blue number is at most as large as every number on the right. The median is the largest blue number, 4.</figcaption></figure>',
'minutes':'<figure class="mi"><ol>'+''.join(f'<li style="--m:{m}" class="{c}"><i></i><b>{n}</b><span>{m} min</span></li>' for n,m,c in(('Understand',3,'k0'),('Example',3,'k0'),('Slow way',3,'k2'),('Fast way',6,'k1'),('Code',12,'k1'),('Test',8,'k3')))+'</ol><figcaption>The width of each step shows its share of the 35 minutes. When a test fails, go back to the code.</figcaption></figure>',
'loop':'<figure class="lp"><ol>'+''.join(f'<li><b>{n}</b><span class="tm0">{t}</span><p>{d}</p></li>' for n,t,d in(('Read a pattern','20 to 30 min','The idea first, then the slow way, then the fast way.'),('Watch the dry run','step by step','Say what will happen before you press Next. Then change the input.'),('Write it yourself','empty editor','No looking. Use the hints one at a time.'),('Repeat it later','next day, next week','If you cannot write it again, you have read it and not learned it.')))+'</ol></figure>',
'mergesort':'<figure class="ml"><dl>'+''.join(f'<dt>{t}</dt><dd>{c}</dd>' for t,c in(('The list',cells('5241')),('Split',cells('52','41')),('Split again',cells('5','2','4','1')),('Join in pairs',cells('25','14')),('Join again',cells('1245'))))+'</dl><figcaption>One number alone is always sorted, so the joining can begin there.</figcaption></figure>',
'fib':'<figure class="dg">'+svg(560,232,(lambda P:''.join(edge(P[a][:2],P[b][:2],25) for a,b in('ab','ac','bd','be','cf','cg','dh','di'))+''.join(dot(x,y,t,'bad' if k in 'cd' else 'hi' if k=='a' else '',25) for k,(x,y,t) in P.items()))({'a':(330,28,'fib 4'),'b':(200,88,'fib 3'),'c':(450,88,'fib 2'),'d':(110,148,'fib 2'),'e':(262,148,'fib 1'),'f':(402,148,'fib 1'),'g':(500,148,'fib 0'),'h':(64,205,'fib 1'),'i':(156,205,'fib 0')}),'The calls of fib(4) as a tree')+'<figcaption>The calls of fib(4). The two red ones are the same work, done twice.</figcaption></figure>',
'c-list':card('list','read by position, add at the end','insert at the front, search for a value','positions, neighbours, subarrays, sorted data'),
'c-dict':card('dict','find, add and remove by key','anything that needs an order','seen before, count, group, pair with a sum'),
'c-stack':card('stack','add and take on top','reach anything below','newest open thing, nested, undo, next larger element'),
'c-queue':card('queue','add at one end, take from the other','reach the middle','order of arrival, level by level, shortest path, last n items'),
'c-heap':card('heap','get the smallest, add an item','search for a value','top k, k-th largest, next cheapest, merge sorted lists'),
'c-linked':card('linked','add or remove at a known node','reach position i, you must walk','nodes with next, find the middle, circle, LRU cache'),
'c-tree':card('tree','find, add and remove, if it is balanced','everything, if it became one long line','parent and child, levels, folders, decisions'),
'c-trie':card('trie','all words with the same start','memory: one node per letter','prefix, autocomplete, word list, tokenizer'),
'c-graph':card('graph','visit all neighbours of a node','questions about the whole graph','connected, reachable, depends on, shortest path, islands'),
'c-union':card('union','join two groups, ask "same group?"','split a group again','groups that grow, connected parts, duplicate accounts')}
two=lambda *q:'<div class="duo">'+''.join(f'<figure class="dg">{S[k]}<figcaption>{c}</figcaption></figure>' for k,c in q)+'</div>'
PIC['stack-queue']=two(('stack','A stack: only the top is used'),('queue','A queue: add on the right, take on the left'))
S['trie3']=svg(330,176,(lambda P:''.join(edge(P[a][:2],P[b][:2],15) for a,b in('rt','to','te','ea','en','rd','dx'))+''.join(dot(x,y,t,'hi' if k in 'oanx' else '',15) for k,(x,y,t) in P.items()))({'r':(150,20,''),'t':(100,64,'t'),'o':(50,108,'o'),'e':(130,108,'e'),'a':(100,152,'a'),'n':(160,152,'n'),'d':(220,64,'d'),'x':(250,108,'o')}),'A trie with the words to, tea, ten and do')
PIC['trie-words']=f'<figure class="dg">{S["trie3"]}<figcaption>The words to, tea, ten and do. Blue nodes have a mark: a word ends there.</figcaption></figure>'
S['choices']=svg(470,196,(lambda P:''.join(edge(P[a][:2],P[b][:2],21) for a,b in('ab','ac','bd','be','cf','cg'))+''.join(f'<rect class="pb {"hi" if k in "defg" else ""}" x="{x-28}" y="{y-15}" width="56" height="30" rx="15"/><text class="pt" x="{x}" y="{y+4.5}">{t}</text>' for k,(x,y,t) in P.items())+sm(126,52,'without 1')+sm(334,52,'with 1')+sm(44,118,'without 2')+sm(206,118,'with 2')+sm(266,118,'without 2')+sm(430,118,'with 2'))({'a':(230,22,'[ ]'),'b':(120,88,'[ ]'),'c':(340,88,'[1]'),'d':(66,158,'[ ]'),'e':(174,158,'[2]'),'f':(288,158,'[1]'),'g':(396,158,'[1,2]')}),'The tree of choices for the subsets of 1 and 2')
PIC['choices']=f'<figure class="dg">{S["choices"]}<figcaption>All subsets of [1, 2]. Each level decides about one number. The blue ends are the results.</figcaption></figure>'
