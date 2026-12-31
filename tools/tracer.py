"""Runs a small function line by line and records what every variable holds.

Notes live in the code as comments that start with '#:'. A note is an f-string, so '{l}' prints the value of l
AFTER that line ran, and '{l_}' its value BEFORE. On an if/while/elif line, 'yes || no' picks the text by the condition.
"""
import sys,re,copy,math,html,random
from collections import deque
NOTE=re.compile(r'\s*#:(\*?)\s?(.*)$')
def split(src):
    lines=[];notes={}
    for i,l in enumerate(src.rstrip('\n').split('\n'),1):
        m=NOTE.search(l)
        if m:notes[i]=(m[2].strip(),bool(m[1]));l=l[:m.start()]
        lines.append(l)
    return '\n'.join(lines),notes
def F(v):
    if isinstance(v,float):return 'inf' if v==math.inf else '-inf' if v==-math.inf else f'{v:.2f}'.rstrip('0').rstrip('.')
    return str(v)
def J(v,top=True):
    if hasattr(v,'tolist'):
        v=v.tolist()
        if isinstance(v,list):
            if v and isinstance(v[0],list):return {'g':[[F(c) for c in r] for r in v]}
            return {'a':[F(c) for c in v]}
    if isinstance(v,deque):return {'a':[str(c) for c in v]}
    if isinstance(v,bool) or v is None:return {'x':str(v)}
    if isinstance(v,float):return {'x':'inf' if v==math.inf else '-inf' if v==-math.inf else f'{v:.4g}'}
    if isinstance(v,int):return {'x':str(v)}
    if isinstance(v,str):return {'x':repr(v)}
    if isinstance(v,(list,tuple)) :
        if v and all(isinstance(r,list) for r in v) and v[0] and len({len(r) for r in v[:-1]}|{len(v[0])})==1 and len(v[-1])<=len(v[0]):return {'g':[[J(c)['x'] if 'x' in J(c) else str(c) for c in r] for r in v]}
        return {'a':[J(c).get('x',str(c)) for c in v]}
    if isinstance(v,dict):return {'d':[[str(k),f'{x:.4g}' if isinstance(x,float) else str(x)] for k,x in v.items()]}
    if isinstance(v,(set,frozenset)):return {'s':[str(k) for k in v]}
    return None
def trace(src,call,ptr,win,hide,tab,g=None,only=None,show=(),cells=()):
    """only: names of the functions to record (default: the one that is called). show: extra rows [(name, expression)]."""
    code,notes=split(src);ns=dict(g or {});exec(compile(code,'<t>','exec'),ns);random.seed(3)
    ev=[];only=set(only or [re.match(r'\w+',call)[0]]);mine=lambda c:c.co_filename=='<t>' and c.co_name in only
    keep=lambda fr:{k:copy.deepcopy(v) for k,v in fr.f_locals.items() if not callable(v)}
    def tr(fr,e,a):
        if not mine(fr.f_code):return None
        fid=len(ev);up=fr.f_back;base=keep(up) if up and mine(up.f_code) and up.f_code is not fr.f_code else {}
        def loc(fr,e,a):
            if e in('line','return'):ev.append((e,fr.f_lineno,{**base,**keep(fr)},fid))
            return loc
        return loc
    sys.settrace(tr)
    try:res=eval(call,ns)
    finally:sys.settrace(None)
    ev=[x for i,x in enumerate(ev) if not(i and x[0]=='line' and ev[i-1][:2]==x[:2] and ev[i-1][3]==x[3])]   # a list built on one line is one step
    lines=code.split('\n');steps=[];rows=[]
    for i,(e,ln,b,fid) in enumerate(ev):
        if e!='line' or ln not in notes:continue
        after=next((x[2] for x in ev[i+1:] if x[3]==fid),b)
        L=lines[ln-1]
        if L.lstrip().startswith('for '):        # the loop has no item left: nothing happens, so no step
            nx=next((x for x in ev[i+1:] if x[3]==fid),None);ind=lambda t:len(t)-len(t.lstrip())
            if nx is None or nx[0]=='return' and nx[1]==ln or ind(lines[nx[1]-1])<=ind(L):continue
        txt,star=notes[ln];env=dict(ns);env.update({k+'_':v for k,v in b.items()});env.update(after)
        m=re.match(r'\s*(?:if|elif|while)\s+(.*?):(?:\s.*)?$',lines[ln-1])
        if ' || ' in txt and m:
            be=dict(ns);be.update(b);ok=bool(eval(m[1],be));txt=txt.split(' || ')[0 if ok else 1]
        note=eval("f'''"+txt+" '''",env).strip()
        if not note:continue   # a note that is empty for this step hides the step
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
        JC=lambda k,v:{'a':['·' if c==' ' else c for c in v]} if k in cells and isinstance(v,str) else J(v)
        V=[[k,JC(k,v)] for k,v in after.items() if k!='_' and k not in hide and J(v) is not None]
        V+=[[k,JC(k,x)] for k,x in ((k,ex(y)) for k,y in show) if x is not None]
        st={'l':ln,'n':note,'v':V}
        if P:st['p']=P
        if W:st['w']=W
        steps.append(st)
        if star and tab:rows.append([str(ex(x)) for _,x in tab])
    assert steps,call
    r=res if res is not None else None
    if hasattr(r,'round') and hasattr(r,'tolist'):r=r.round(2).tolist()
    return code,{'steps':steps,'res':repr(r) if r is not None else None,'tab':{'c':[c for c,_ in tab],'r':rows} if rows else None}
