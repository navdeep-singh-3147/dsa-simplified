"""Runs a small function line by line and records what every variable holds.

Notes live in the code as comments that start with '#:'. A note is an f-string, so '{l}' prints the value of l
AFTER that line ran, and '{l_}' its value BEFORE. On an if/while/elif line, 'yes || no' picks the text by the condition.
"""
import sys,re,copy,math,html,random,itertools
from collections import deque
NOTE=re.compile(r'\s*#:(\*?)\s?(.*)$')
def split(src):
    lines=[];notes={}
    for i,l in enumerate(src.rstrip('\n').split('\n'),1):
        m=NOTE.search(l)
        if m:notes[i]=(m[2].strip(),bool(m[1]));l=l[:m.start()]
        lines.append(l)
    return '\n'.join(lines),notes
UID=itertools.count(1)
class ListNode:
    def __init__(self,val=0,next=None):self.val,self.next,self._id=val,next,next_id()
    def __repr__(self):return str(self.val)
class TreeNode:
    def __init__(self,val=0,left=None,right=None):self.val,self.left,self.right,self._id=val,left,right,next_id()
    def __repr__(self):return str(self.val)
def next_id():return next(UID)
isn=lambda v:type(v).__name__=='ListNode' and hasattr(v,'_id')
ist=lambda v:type(v).__name__=='TreeNode' and hasattr(v,'_id')
def chains(named):
    """Every linked list that the named nodes can reach, as rows of boxes with the names below them."""
    N={};todo=[n for _,n in named]
    while todo:
        n=todo.pop()
        while n is not None and n._id not in N:N[n._id]=n;n=n.next
    into={n.next._id for n in N.values() if n.next is not None};rows=[];seen=set()
    lab={}
    for k,n in named:
        if k:lab.setdefault(n._id,[]).append(k)
    for start in sorted(set(N)-into)+sorted(N):
        if start in seen:continue
        n=N[start];c=[]
        while n is not None and n._id not in seen:seen.add(n._id);c.append([str(n.val),', '.join(lab.get(n._id,[]))]);n=n.next
        rows.append({'c':c,'e':'None' if n is None else f'to {n.val}'})
    return rows
def forest(roots,named,path=()):
    """Places every node: x from the order left, node, right; y from the depth."""
    lab={}
    for k,n in named:lab.setdefault(n._id,[]).append(k)
    out=[];edges=[];seen=set();x=[0]
    def walk(n,d):
        if n._id in seen:return None
        seen.add(n._id);a=walk(n.left,d+1) if n.left else None
        i=len(out);out.append([x[0],d,str(n.val),', '.join(lab.get(n._id,[])),int(n._id in path)]);x[0]+=1
        b=walk(n.right,d+1) if n.right else None
        for c in(a,b):
            if c is not None:edges.append([i,c])
        return i
    below=set()
    def mark(n):
        for c in(n.left,n.right):
            if c and c._id not in below:below.add(c._id);mark(c)
    for r in roots:mark(r)
    for r in sorted({r._id:r for r in roots}.values(),key=lambda r:r._id):
        if r._id not in below:
            if out:x[0]+=1
            walk(r,0)
    return {'t':out,'e':edges}
def heaptree(a):
    class Q:pass
    Ns=[]
    for i,v in enumerate(a):
        q=Q();q._id=i;q.val=str(v[0]) if isinstance(v,tuple) else str(v);q.left=q.right=None;Ns.append(q)
        if i:setattr(Ns[(i-1)//2],'left' if i%2 else 'right',q)
    return forest(Ns[:1],[])
def trietree(root,named):
    """A trie made of dicts. Tinted nodes end a word; the key $ marks them."""
    lab={}
    for k,n in named:lab.setdefault(id(n),[]).append(k)
    out=[];edges=[];x=[0]
    def walk(n,d,t):
        i=len(out);out.append([0,d,t,', '.join(lab.get(id(n),[])),int('$' in n)]);xs=[]
        for c,m in n.items():
            if c=='$' or not isinstance(m,dict):continue
            j=walk(m,d+1,c);edges.append([i,j]);xs.append(out[j][0])
        if xs:out[i][0]=(xs[0]+xs[-1])/2
        else:out[i][0]=x[0];x[0]+=1
        return i
    walk(root,0,'·');return {'t':out,'e':edges}
def F(v):
    if isinstance(v,float):return 'inf' if v==math.inf else '-inf' if v==-math.inf else f'{v:.2f}'.rstrip('0').rstrip('.')
    return str(v)
SHAPES=[0]       # 1: dry runs show the shape next to an array
def J_list(v):return {'g':[[F(c) for c in r] for r in v]} if v and isinstance(v[0],list) else {'a':[F(c) for c in v]}
def J(v,top=True):
    if hasattr(v,'tolist'):
        sh=getattr(v,'shape',());v=v.tolist()
        if SHAPES[0] and len(sh)>2:              # several small tables, one next to the other
            w,q=v,list(sh)
            while len(q)>3 and q[0]==1:w=w[0];q=q[1:]
            if len(q)==3 and 0<q[0]<=4 and math.prod(q)<=40:return {'m':[[[F(c) for c in r] for r in g] for g in w],'s':str(sh)}
        if len(sh)>2 or len(sh) and math.prod(sh)>160:return {'x':f"{math.prod(sh)} numbers",'s':str(sh)}
        if isinstance(v,list) and SHAPES[0]:
            SHAPES[0]=0
            try:return {**J_list(v),'s':str(sh)}
            finally:SHAPES[0]=1
        if isinstance(v,list):
            if v and isinstance(v[0],list):return {'g':[[c if isinstance(c,str) and len(c)==1 else F(c) for c in r] for r in v]}
            return {'a':[F(c) for c in v]}
    if isinstance(v,deque):return {'a':[str(c) for c in v]}
    if isinstance(v,bool) or v is None:return {'x':str(v)}
    if isinstance(v,float):return {'x':'inf' if v==math.inf else '-inf' if v==-math.inf else f'{v:.4g}'}
    if isinstance(v,int):return {'x':str(v)}
    if isinstance(v,str):return {'x':repr(v)}
    if isinstance(v,(list,tuple)) :
        if v and all(isinstance(r,list) for r in v) and v[0] and len({len(r) for r in v[:-1]}|{len(v[0])})==1 and len(v[-1])<=len(v[0]):return {'g':[[c if isinstance(c,str) and len(c)==1 else J(c)['x'] if 'x' in J(c) else str(c) for c in r] for r in v]}
        return {'a':[(J(c) or {}).get('x',str(c)) for c in v]}
    if isinstance(v,dict):return {'d':[[str(k),f'{x:.4g}' if isinstance(x,float) else str(x)] for k,x in v.items()]}
    if isinstance(v,(set,frozenset)):return {'s':[str(k) for k in v]}
    return None
def trace(src,call,ptr,win,hide,tab,g=None,only=None,show=(),cells=(),stack=None,heaps=(),names=(),trie=None,graph=None):
    """only: names of the functions to record (default: the one that is called). show: extra rows [(name, expression)]."""
    code,notes=split(src);ns=dict(g or {});exec(compile(code,'<t>','exec'),ns);random.seed(3)
    if not only:
        defs=re.findall(r'^def (\w+)',code,re.M);only=[next((d for d in defs if re.search(r'\b'+d+r'\b',call)),re.match(r'\w+',call)[0])]
    ev=[];only=set(only);mine=lambda c:c.co_filename=='<t>' and c.co_name in only
    raw=lambda fr:{k:list(v) if type(v).__name__ in('dict_values','dict_keys','dict_items') else v for k,v in fr.f_locals.items() if not callable(v) and type(v).__name__ not in('generator','list_iterator','tuple_iterator','str_iterator','range_iterator','zip','enumerate','map','module')}
    def snap(fr,base):
        """Copies all variables at once, so that two names for one node stay one node."""
        d={**base,**raw(fr)};fs=[];f=fr
        while f:
            if mine(f.f_code):fs.append(f)
            f=f.f_back
        fs.reverse();d['.top']=[v for f in fs[:1] for v in f.f_locals.values() if ist(v) or isn(v)]
        d['.path']=[next((v for v in f.f_locals.values() if ist(v)),None) for f in fs]
        d['.fn']={k:v for f in(fr,fr.f_back) if f and f.f_code.co_filename=='<t>' for k,v in f.f_locals.items() if callable(v)}
        f=fr;out=[]
        while f:
            if f.f_code.co_filename=='<t>' and not mine(f.f_code) and f.f_code.co_name!='<module>':out.append(raw(f))
            f=f.f_back
        d['.outer']={k:v for q in reversed(out) for k,v in q.items()}        # variables of the functions around it, for the notes only
        if stack:
            cs=[]
            for f in fs:
                try:cs.append(str(eval(stack,{**ns,**f.f_locals})))
                except Exception:pass
            d['.stack']=cs
        return copy.deepcopy(d,{id(v):v for v in ns.values() if type(v) is object})       # marks such as EMPTY = object() stay themselves
    def tr(fr,e,a):
        if not mine(fr.f_code):return None
        fid=len(ev);up=fr.f_back;base=raw(up) if up and mine(up.f_code) and up.f_code is not fr.f_code else {}
        def loc(fr,e,a):
            if e in('line','return'):ev.append((e,fr.f_lineno,snap(fr,base),fid))
            return loc
        return loc
    sys.settrace(tr)
    try:res=eval(call,ns)
    finally:sys.settrace(None)
    ev=[x for i,x in enumerate(ev) if not(i and x[0]=='line' and ev[i-1][:2]==x[:2] and ev[i-1][3]==x[3])]   # a list built on one line is one step
    lines=code.split('\n');steps=[];rows=[]
    nodev={k for x in ev for k,v in x[2].items() if k[0]!='.' and (isn(v) or ist(v))};treev=any(ist(v) for x in ev for v in x[2].values())
    for i,(e,ln,b,fid) in enumerate(ev):
        if e!='line' or ln not in notes:continue
        after=next((x[2] for x in ev[i+1:] if x[3]==fid),b)
        L=lines[ln-1]
        if L.lstrip().startswith('for '):        # the loop has no item left: nothing happens, so no step
            nx=next((x for x in ev[i+1:] if x[3]==fid),None);ind=lambda t:len(t)-len(t.lstrip())
            if nx is None or nx[0]=='return' and nx[1]==ln or ind(lines[nx[1]-1])<=ind(L):continue
        txt,star=notes[ln];env=dict(ns);env.update(b.get('.outer',{}));env.update(after.get('.outer',{}));env.update(after.get('.fn',{}));env.update({k+'_':v for k,v in b.items() if k[0]!='.'});env.update(after)
        m=re.match(r'\s*(?:if|elif|while)\s+(.*?):(?:\s.*)?$',lines[ln-1])
        if ' || ' in txt and m:
            be=dict(ns);be.update(b.get('.outer',{}));be.update(b.get('.fn',{}));be.update(b);ok=bool(eval(m[1],be));txt=txt.split(' || ')[0 if ok else 1]
        note=eval("f'''"+txt+" '''",env).strip();note=re.sub(r'(?<![\d.,-])\b1 (open condition|rotten orange|flight|stop|email|account|open bracket|pair|choice|cell|possible way|more way|number|use|visit|queen|day|digit|bracket|node|item|step|time|coin|way|letter|change|round|word|task|place|minute|point|island|call|row|one|edge|place|group|room|coin|level|bar|byte|token|user|request)s\b',r'1 \1',re.sub(r'\binf\b','∞',note.replace('``','an empty text').replace('There are 1 ','There is 1 ')))
        if not note:continue   # a note that is empty for this step hides the step
        def ex(x):
            try:return eval(x,env)
            except Exception:return None
        if note.startswith('an empty text'):note='A'+note[1:]
        P={}
        for arr,ps in ptr.items():
            out=[]
            for nm,x in ps:
                v=ex(x)
                if isinstance(v,int):out.append([nm,v])
            if out:P[arr]=out
        W={}
        for arr,(x,y) in win.items():
            p,q=ex(x),ex(y)
            if isinstance(p,int) and isinstance(q,int) and p<=q:W[arr]=[p,q]
        JC=lambda k,v:{'a':['·' if c==' ' else c for c in v]} if k in cells and isinstance(v,str) else J(v)
        V=[[k,JC(k,v)] for k,v in after.items() if k!='_' and k[0]!='.' and k not in hide and k not in nodev and J(v) is not None]
        V+=[[k,JC(k,x)] for k,x in ((k,ex(y)) for k,y in show) if x is not None]
        nm=[(k,after[k]) for k in sorted(nodev) if after.get(k) is not None and (k not in hide) and (isn(after[k]) or ist(after[k]))]
        extra=[(k,ex(y)) for k,y in names];nm+=[(k,v) for k,v in extra if isn(v) or ist(v)]
        none=[k for k in sorted(nodev) if k in after and after[k] is None and k not in hide]
        if treev:
            roots=[v for v in after['.top'] if ist(v)]+[v for _,v in nm if ist(v)]+[v for v in after['.path'] if v is not None]
            V.insert(0,['tree',{**forest(roots,nm,{v._id for v in after['.path'] if v is not None}),'z':none}])
        elif nodev or any(isn(v) for _,v in nm):V.insert(0,['list',{'n':chains(nm+[('',v) for v in after['.top'] if isn(v)]),'z':none}])
        if trie and isinstance(ex(trie),dict):
            T=ex(trie);ids=set()
            def every(n):
                ids.add(id(n));[every(m) for m in n.values() if isinstance(m,dict)]
            every(T);V=[x for x in V if id(after.get(x[0])) not in ids and x[0]!=trie];V.insert(0,['trie',{**trietree(T,[(k,v) for k,v in after.items() if k[0]!='.' and isinstance(v,dict) and id(v) in ids and v is not T]),'z':[]}])
        for h in heaps:
            if ex(h) is not None:V.insert(0,[h+' as a tree',{**heaptree(ex(h)),'z':[]}])
        if graph:
            pos=graph['pos'];on=ex(graph.get('on','None'));dn=ex(graph.get('done','()')) or ();lb=ex(graph.get('label','None')) or {};E=ex(graph['edges']) or []
            on=on if isinstance(on,(list,set,tuple)) and graph.get('many') else [on];ix=list(pos);st_=[str(x) for x in on];sd=[str(x) for x in dn];lb={str(k):F(v) if not isinstance(v,str) else v for k,v in lb.items()}
            V.insert(0,['graph',{'t':[[x,y,k,lb.get(k,''),int(k in sd),int(k in st_)] for k,(x,y) in pos.items()],'e':[[ix.index(str(e[0])),ix.index(str(e[1]))] for e in E],'w':[F(e[2]) if len(e)>2 else '' for e in E],'d':int('arrow' in graph),'z':[]}])
        if stack:V.append(['call stack',{'a':after.get('.stack',[])}])
        st={'l':ln,'n':note,'v':V}
        if P:st['p']=P
        if W:st['w']=W
        steps.append(st)
        if star and tab:rows.append([str(ex(x)) for _,x in tab])
    assert steps,call
    r=res if res is not None else None
    if hasattr(r,'round') and hasattr(r,'tolist'):r=r.round(2).tolist()
    return code,{'steps':steps,'res':(f'the node {r.val}' if isn(r) or ist(r) else repr(r)) if r is not None else None,'tab':{'c':[c for c,_ in tab],'r':rows} if rows else None}
