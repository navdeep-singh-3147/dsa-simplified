"""Runs a small function line by line and records what every variable holds.

Notes live in the code as comments that start with '#:'. A note is an f-string, so '{l}' prints the value of l
AFTER that line ran, and '{l_}' its value BEFORE. On an if/while/elif line, 'yes || no' picks the text by the condition.
"""
import sys,re,copy,math,html
from collections import deque
NOTE=re.compile(r'\s*#:(\*?)\s?(.*)$')
def split(src):
    lines=[];notes={}
    for i,l in enumerate(src.rstrip('\n').split('\n'),1):
        m=NOTE.search(l)
        if m:notes[i]=(m[2].strip(),bool(m[1]));l=l[:m.start()]
        lines.append(l)
    return '\n'.join(lines),notes
def J(v,top=True):
    if isinstance(v,deque):return {'a':[str(c) for c in v]}
    if isinstance(v,bool) or v is None:return {'x':str(v)}
    if isinstance(v,float):return {'x':'inf' if v==math.inf else '-inf' if v==-math.inf else f'{v:.4g}'}
    if isinstance(v,int):return {'x':str(v)}
    if isinstance(v,str):return {'x':repr(v)}
    if isinstance(v,(list,tuple)) :
        if v and all(isinstance(r,list) for r in v):return {'g':[[J(c)['x'] if 'x' in J(c) else str(c) for c in r] for r in v]}
        return {'a':[J(c).get('x',str(c)) for c in v]}
    if isinstance(v,dict):return {'d':[[str(k),str(x)] for k,x in v.items()]}
    if isinstance(v,(set,frozenset)):return {'s':[str(k) for k in v]}
    return None
def trace(src,call,ptr,win,hide,tab,g=None):
    code,notes=split(src);ns=dict(g or {});exec(compile(code,'<t>','exec'),ns)
    ev=[];fn=re.match(r'\w+',call)[0];target=ns[fn].__code__
    def tr(fr,e,a):
        if fr.f_code is not target:return None
        def loc(fr,e,a):
            if e in('line','return'):ev.append((e,fr.f_lineno,{k:copy.deepcopy(v) for k,v in fr.f_locals.items() if not callable(v)},a))
            return loc
        return loc
    sys.settrace(tr)
    try:res=eval(call,ns)
    finally:sys.settrace(None)
    lines=code.split('\n');steps=[];rows=[]
    for i,(e,ln,b,a) in enumerate(ev):
        if e!='line' or ln not in notes:continue
        after=ev[i+1][2] if i+1<len(ev) else b
        txt,star=notes[ln];env=dict(ns);env.update({k+'_':v for k,v in b.items()});env.update(after)
        m=re.match(r'\s*(?:if|elif|while)\s+(.*?):(?:\s.*)?$',lines[ln-1])
        if ' || ' in txt and m:
            be=dict(ns);be.update(b);ok=bool(eval(m[1],be));txt=txt.split(' || ')[0 if ok else 1]
        note=eval('f'+repr(txt),env)
        def ex(x):
            try:return eval(x,env)
            except Exception:return None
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
        V=[[k,J(v)] for k,v in after.items() if k not in hide and J(v) is not None]
        st={'l':ln,'n':note,'v':V}
        if P:st['p']=P
        if W:st['w']=W
        steps.append(st)
        if star and tab:rows.append([str(ex(x)) for _,x in tab])
    assert steps,call
    r=res if res is not None else None
    return code,{'steps':steps,'res':repr(r) if r is not None else None,'tab':{'c':[c for c,_ in tab],'r':rows} if rows else None}
