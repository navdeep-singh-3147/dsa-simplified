"""Builds pages/*.html from src/*.md, runs every example, records every dry run and checks every solution.
Usage: python3 tools/build.py            Output: pages/*.html, pages/heads.json, pages/labs.json, index.html
"""
import re,html,json,subprocess,sys,pathlib,markdown,tempfile,hashlib
HERE=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
from tracer import trace,split
from terms import T
from pictures import PIC
from nav import NAVS,LANGS,pages
ROOT=HERE.parent;SRC=ROOT/'src'/'python';OUT=ROOT/'pages'/'python';OUT.mkdir(parents=True,exist_ok=True)
CACHE=HERE/'run-cache.json';RC=json.loads(CACHE.read_text()) if CACHE.exists() else {}
esc=lambda s:html.escape(s,quote=True)
def md(t):return markdown.markdown(t,extensions=['tables','sane_lists'])
def mi(t):return re.sub(r'^<p>(.*)</p>$',r'\1',md(t),flags=re.S)
def flow(pid,k,cap,body):
    cols=[];edges=[]
    for l in body.strip().splitlines():
        l=l.strip()
        if l.startswith('col:'):cols.append([[x.strip() for x in n.split('|')] for n in l[4:].split(';;')])
        elif l.startswith('edge:'):edges+=[e.strip() for e in re.split(r',\s*(?=[a-z0-9]+>)',l[5:]) if e.strip()]
    E=[]
    for e in edges:
        m=re.match(r'([a-z0-9]+)>([a-z0-9]+)([\^_]?)(?::(.*))?$',e);assert m,e;E.append(m.groups())
    ci={n[0]:i for i,c in enumerate(cols) for n in c}
    W=[max(max(len(n[1])*7+24,len(n[2])*5.7+20) for n in c) for c in cols]
    gap=[34]*(len(cols)-1)
    for a,b,r,l in E:
        if l and not r and ci[b]==ci[a]+1:gap[ci[a]]=max(gap[ci[a]],len(l)*5.6+26)
    H=51;vg=16;hmax=max(len(c)*H+(len(c)-1)*vg for c in cols)
    top=30 if any(e[2]=='^' for e in E) else 2
    P={};x=2
    for i,c in enumerate(cols):
        h=len(c)*H+(len(c)-1)*vg;y=top+(hmax-h)/2
        for n in c:P[n[0]]=(x,y,W[i],n);y+=H+vg
        x+=W[i]+(gap[i] if i<len(gap) else 0)
    tw=x+2;bot=top+hmax;th=bot+(34 if any(e[2]=='_' for e in E) else 2)
    if tw>890:print('WIDE',pid,cap,round(tw))
    mk=f'mk{pid}{k}'.replace('-','');s='';lab=''
    for a,b,r,l in E:
        xa,ya,wa,_=P[a];xb,yb,wb,_=P[b];tx=ty=0
        if r:
            yy=(top-20) if r=='^' else bot+18;s0=ya if r=='^' else ya+H;s1=(yb-3) if r=='^' else yb+H+3
            ax=xa+wa/2;bx=xb+wb/2;d=f'M{ax:.1f} {s0:.1f}V{yy:.1f}H{bx:.1f}V{s1:.1f}';tx=(ax+bx)/2;ty=yy+3.5
        elif ci[a]==ci[b]:
            ax=xa+wa/2;dn=yb>ya;d=f'M{ax:.1f} {ya+H if dn else ya:.1f}V{yb-3 if dn else yb+H+3:.1f}';tx=ax+4+len(l or "")*2.8;ty=(ya+yb+H)/2+3
        elif ci[b]>ci[a]:
            x1=xa+wa+2;x2=xb-3;y1=ya+H/2;y2=yb+H/2;m=(x1+x2)/2
            d=f'M{x1:.1f} {y1:.1f}H{x2:.1f}' if abs(y1-y2)<1 else f'M{x1:.1f} {y1:.1f}C{m:.1f} {y1:.1f} {m:.1f} {y2:.1f} {x2:.1f} {y2:.1f}'
            tx=m;ty=(y1+y2)/2-(6 if abs(y1-y2)<1 else -3)
        else:raise SystemExit(f'back edge needs _ or ^: {a}>{b}')
        s+=f'<path class="ed" d="{d}" marker-end="url(#{mk})"/>'
        if l:lab+=f'<text class="el" x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle">{esc(l)}</text>'
    for i,(X,Y,w,n) in P.items():
        s+=f'<g class="nd n-{n[3]}" data-t="{esc(n[1])}" data-d="{esc(n[4])}"{"".join(f' data-{k}="{esc(v)}"' for k,v in zip("wox",n[5:]) if v)}><rect x="{X:.1f}" y="{Y:.1f}" width="{w:.1f}" height="{H}" rx="9"/><text class="nt" x="{X+w/2:.1f}" y="{Y+22:.1f}" text-anchor="middle">{esc(n[1])}</text><text class="ns" x="{X+w/2:.1f}" y="{Y+37:.1f}" text-anchor="middle">{esc(n[2])}</text></g>'
    return f'<figure class="ix flow"><div class="fs"><svg viewBox="0 0 {tw:.0f} {th:.0f}" style="width:{tw:.0f}px" role="img" aria-label="{esc(cap)}"><defs><marker id="{mk}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M1 1L7 4L1 7" class="ah"/></marker></defs>{s}{lab}</svg></div><figcaption>{esc(cap)}</figcaption></figure>'
def run(code):
    if code in RC:return RC[code]
    with tempfile.TemporaryDirectory() as d:
        r=subprocess.run([sys.executable,'-c',(__import__('helpers').NODES if re.search(r'\b(tree|levels|ll|vals|TreeNode|ListNode)\(',code) and not re.search(r'class (Tree|List)Node',code) else '')+code],capture_output=True,text=True,timeout=240,cwd=d)
    if r.returncode:raise SystemExit(r.stderr+code[:300])
    RC[code]=r.stdout;return r.stdout
SKIP={'header','small','pre','code','a','button','summary','h2','h3','h4','svg','script','th','figure','textarea'}
TR=re.compile(r'(?<![\w-])(?:'+'|'.join(f'(?P<t{i}>{p})' for i,(p,_,_) in enumerate(T))+r')(?![\w-])',re.I)
def terms(h):
    seen=set();out=[];deep=0
    for part in re.split(r'(<[^>]+>)',h):
        if part.startswith('<'):
            m=re.match(r'</?(\w+)',part)
            if m and m[1] in SKIP and not part.endswith('/>'):deep+=-1 if part[1]=='/' else 1
            out.append(part);continue
        if deep:out.append(part);continue
        def f(m):
            i=int(m.lastgroup[1:])
            if i in seen:return m[0]
            seen.add(i);return f'<button type="button" class="tm" data-n="{esc(T[i][1])}" data-x="{esc(T[i][2])}">{m[0]}</button>'
        out.append(TR.sub(f,part))
    return ''.join(out)
TRICKS=[];LABS={};ntr=[0]
def topics():
    """src/python/topics/*.txt: everything about the problems of one topic in one file. Returns the same texts as problems.txt,
    approaches.txt, runs.txt and drills.txt. The best solution is the code of the dry run, without its notes."""
    import ast;P=A=R=D=''
    for f in sorted((SRC/'topics').glob('*.txt')):
        t=f.read_text();name=re.match(r'@topic (.+)\n',t)[1];probs,_,dr=t.partition('\n==== DRILLS\n')
        for part in re.split(r'^#### ',probs,flags=re.M)[1:]:
            head,rest=part.split('\n',1);i=head.split(' | ')[0];first,*ss=re.split(r'^== ',rest,flags=re.M);S={};ways=''
            for x in ss:
                h,body=x.split('\n',1)
                if h.startswith('way '):ways+='=== '+h[4:]+'\n'+body
                elif h.startswith('best '):
                    q=[y.strip() for y in h[5:].split(' | ')];ways+=f"=== {q[2] if len(q)>2 else 'Best'} | {q[0]} | {q[1]}\n"+body.replace('---count','---code\n@sol\n---count',1)
                else:S[h.strip()]=body
            conf,code=S['run'].split('\n---\n',1);sol=split(code)[0].strip('\n');src=sol.split('\n');st=[]
            if re.search(helpers.NODE_USE,S['tests']+sol):st.append('# ListNode has .val and .next. It is already defined.\n' if 'll(' in S['tests'] or 'ListNode' in sol else '# TreeNode has .val, .left and .right. It is already defined.\n')
            for n in ast.parse(sol).body:
                line=lambda q:'\n'.join(src[q.lineno-1:q.body[0].lineno-1]).split('#')[0].rstrip() if q.body[0].lineno>q.lineno else src[q.lineno-1]
                if isinstance(n,ast.FunctionDef) and re.search(r'\b'+n.name+r'\b',S['tests']):st.append(src[n.lineno-1].split('  #')[0].rstrip()+'\n    pass\n')
                if isinstance(n,ast.ClassDef) and re.search(r'\b'+n.name+r'\b',S['tests']):st.append(src[n.lineno-1]+'\n'+'\n'.join(src[m.lineno-1].split('  #')[0].rstrip()+'\n        pass\n' for m in n.body if isinstance(m,ast.FunctionDef) and (m.name=='__init__' or not m.name.startswith('_'))))
            if 'start' in S:st=[S['start']]                  # a debugging round starts with broken code
            elif re.search(r'\bnp\.',S['tests']+sol) and not any('import numpy' in x for x in st):st.insert(0,'import numpy as np\n')
            assert st,i
            P+=f"#### {head}\n== task\n{first.strip()}\n== hints\n{S['hints'].strip()}\n== start\n"+'\n'.join(st)+f"== tests\n{S['tests'].strip()}\n== sol\n{sol}\n== why\n{S['why'].strip()}\n"
            A+=f'#### {i}\n'+''.join(f'ask: {l}\n' for l in S['ask'].strip().split('\n'))+ways
            R+=f'#### {i}\n{conf}\n---\n{code}\n'
        for part in re.split(r'^## ',dr,flags=re.M)[1:]:
            h,x=part.split('\n',1);D+=f'## {h} | {name}\n{x}'
    return dict(problems=P,approaches=A,runs=R,drills=D)
TX={}
def text(n):
    if not TX:TX.update(topics())
    return (SRC/(n+'.txt')).read_text()+'\n'+TX[n]
TITLES={i:t for i,t,_ in pages('python')};WHERE={i:w for i,_,w in pages('python')}
def names(s):
    o=[]
    for x in [q.strip() for q in s.split(',')]:
        a,_,b=x.partition('=');o.append((a.strip(),(b or a).strip()))
    return o
BYFILE={};RUNS={};HNS={}
def bestruns():
    """runs.txt: one dry run for the best solution of every problem."""
    import ast
    for part in re.split(r'^#### ',text('runs'),flags=re.M)[1:]:
        h,_,body=part.partition('\n');i,_,f=[x.strip() for x in h.partition('=')];assert i in LABS,i
        if f:RUNS[i]=f;continue
        dorun(i,f'{i}.py | {LABS[i]["t"]}',body);RUNS[i]=d=BYFILE.pop(f'{i}.py')
        assert ast.dump(ast.parse(d['code']))==ast.dump(ast.parse(LABS[i]['sol'])),('the dry run shows other code',i)
        for r in d['runs']:assert r['steps'],(i,r['call'])
    miss=set(LABS)-set(RUNS);assert not miss,('no dry run',miss)
def dorun(pid,head,body):
    f,_,title=head.partition('|');conf,code=body.split('\n---\n',1);ptr={};win={};hide=set();tab=[];runs=[];only=None;show=[];cells=[];stack=None;heaps=[];nms=[];trie=None;G={};tracer.SHAPES[0]=0
    for l in conf.strip().splitlines():
        k,_,v=l.partition(': ')
        if k.startswith('ptr '):ptr[k[4:]]=names(v)
        elif k.startswith('win '):win[k[4:]]=[x.strip() for x in v.split('..')]
        elif k=='hide':hide|={x.strip() for x in v.split(',')}
        elif k=='tab':tab=[(a.strip(),(b or a).strip()) for a,_,b in (x.partition('=') for x in v.split(';'))]
        elif k=='trace':only=[x.strip() for x in v.split(',')]
        elif k=='stack':stack=v
        elif k=='heap':heaps=[x.strip() for x in v.split(',')]
        elif k=='trie':trie=v
        elif k=='shapes':tracer.SHAPES[0]=1
        elif k in('graph','edges','on','done','label','arrow','many'):G[k]=v.split(' || ')
        elif k=='names':nms=names(v)
        elif k=='cells':cells=[x.strip() for x in v.split(',')]
        elif k=='show':show=[tuple(y.strip() for y in x.split('=',1)) for x in v.split(' ;; ')]
        elif k=='run':runs.append([x.strip() for x in v.split(' | ')])
        else:raise SystemExit(f'{pid}: {l}')
    R=[];clean=''
    for nr,(call,lab) in enumerate(runs):
        gr={k:v[min(nr,len(v)-1)] for k,v in G.items()} if G else None
        if gr:gr['pos']={q.split()[0]:(float(q.split()[1]),float(q.split()[2])) for q in gr['graph'].split(',')}
        clean,t=trace(code,call,ptr,win,hide,tab,HNS,only,show,cells,stack,heaps,nms,trie,gr);t.update(call=call,label=lab);R.append(t)
        if len(t['steps'])>70:print('LONG',pid,call,len(t['steps']))
    ntr[0]+=len(R)
    d={'title':title.strip(),'file':f.strip(),'code':clean,'runs':R}
    BYFILE[f.strip()]=d
    return trbox(d)
def trbox(d):
    return f'<div class="w tr"><header>{esc(d["title"])}<small>Dry run · step through the code</small></header><div class="wb"></div><script type="application/json">'+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script></div>'
def page(p):
    t=p.read_text();pid=p.stem;hold=[];k=[0]
    def H(s):hold.append(s);return f'\n\nHOLD{len(hold)-1}X\n\n'
    meta,t=t.split('\n---\n',1);M=dict(l.split(': ',1) for l in meta.strip().splitlines())
    N=lambda l:[x for x in LABS.values() if x['lvl']==l]
    for l in('must','ml','extra'):
        t=t.replace(f'@@N {l}@@',str(len(N(l)))).replace(f'@@H {l}@@',str(round(sum(x['m'] for x in N(l))/60)))
    t=t.replace('@@DRILLS@@',str(len(DRILLS)))
    t=re.sub(r'^@trace ([^\n]*)\n(.*?)^@end$',lambda m:H(dorun(pid,m[1],m[2])),t,flags=re.S|re.M)
    def code(m):
        lang,rn,f,c=m[1],m[2],(m[3] or '').strip(),m[4].rstrip('\n')
        s=f'<pre data-lang="{lang}" data-file="{esc(f)}"><code>{html.escape(c,quote=False)}</code></pre>'
        if rn:s='<div class="io">'+s+f'<pre data-lang="out" data-file="Output"><code>{html.escape(run(c).rstrip(),quote=False)}</code></pre></div>'
        return H(s)
    import pictures as pc
    t=re.sub(r'^@tree ([^\n]+)$',lambda m:H(pc.tree_fig(m[1])),t,flags=re.M)
    t=re.sub(r'^@chain ([^\n]+)$',lambda m:H(pc.chain_fig(m[1])),t,flags=re.M)
    t=re.sub(r'^@graph ([^\n]+)\n(.*?)^@end$',lambda m:H(pc.graph_fig(m[1],m[2])),t,flags=re.S|re.M)
    t=re.sub(r'^@choose\n(.*?)^@end$',lambda m:H(pc.choose(m[1])),t,flags=re.S|re.M)
    t=re.sub(r'^@pic ([\w-]+)$',lambda m:H(PIC[m[1]]),t,flags=re.M)
    t=re.sub(r'^@dry (\w+)$',lambda m:H('<p><strong>Watch the best solution run:</strong></p>'+trbox(RUNS[m[1]])),t,flags=re.M)
    t=re.sub(r'^@ladder (\w+)$',lambda m:H(ladder(m[1])),t,flags=re.M)
    t=re.sub(r'^```(\w+)( run)?(?: ([^\n]*))?\n(.*?)^```$',code,t,flags=re.S|re.M)
    def fl(m):k[0]+=1;return H(flow(pid,k[0],m[1].strip(),m[2]))
    t=re.sub(r'^@flow ([^\n]*)\n(.*?)^@end$',fl,t,flags=re.S|re.M)
    t=re.sub(r'^@html\n(.*?)^@end$',lambda m:H(m[1]),t,flags=re.S|re.M)
    def lab(m):
        if m[1] not in LABS:raise SystemExit(f'{pid}: no lab {m[1]}')
        return f'<a class="solve" href="#problems" data-lab="{m[1]}">{esc(LABS[m[1]]["t"])}</a>'
    t=re.sub(r'\{\{(\w+)\}\}',lab,t)
    def box(m):
        c,h,b=m[1],(m[2] or '').strip(),m[3]
        if c=='q':return H(f'<details class="qa"><summary><span>{mi(h)}</span></summary><div>{md(b)}</div></details>')
        if c=='live':
            N={'I':('i','Interviewer'),'Y':('y','You'),'N':('n','Why this works')};o=''
            for l in b.strip().splitlines():
                a,x=l.split(': ',1);o+=f'<div class="tn {N[a][0]}"><b>{N[a][1]}</b>{md(x)}</div>'
            return H(f'<div class="live"><h4>{esc(h)}</h4>{o}</div>')
        if c=='interview':
            q=[]
            for part in b.split('\n---\n'):
                d=dict(l.split(': ',1) for l in part.strip().splitlines());assert set(d)-{'C'}=={'T','Q','W','S','N'},d
                q.append({'t':int(d['T']),**({'c':CODE[int(d['C'])]} if 'C' in d else {}),**{x.lower():mi(d[x]) for x in 'QWSN'}})
            return H('<div id="mockUI"></div><script type="application/json" id="ivData">'+json.dumps(q,ensure_ascii=False).replace('</','<\\/')+'</script>')
        if c=='trick':
            TRICKS.append((pid,h,b.strip()));return H(f'<div class="trick" ><h4 data-src="{esc(plain(mi(h)))}">Trick: {mi(h)}</h4>{md(b)}</div>')
        if c=='steps':return H(re.sub('<ol>','<ol class="walk">',md(b),count=1))
        if c=='refs':return H(re.sub('<ol>','<ol class="refs">',md(b),count=1))
        if c=='more':return H(f'<details class="qa more"><summary><span>{esc(h)}</span></summary><div>{md(b)}</div></details>')
        return H(f'<div class="{c}"><h4>{mi(h or "Say it in the interview")}</h4>{md(b)}</div>')
    t=re.sub(r'^@(q|say|note|warn|keys|tip|trick|steps|refs|more|live|interview)(?: ([^\n]*))?\n(.*?)^@end$',box,t,flags=re.S|re.M)
    m=re.search(r'@@TRICKS (.+?)@@',t)
    if m:
        o='';last=None
        for a,h,x in sorted(TRICKS,key=lambda x:list(TITLES).index(x[0])):
            if topic(a)!=m[1] and not (m[1]=="Arrays" and topic(a)=='AI and ML'):continue
            if a!=last:o+=f'\n\n### {TITLES[a]}\n\n';last=a
            x=re.sub(r'HOLD(\d+)X','',x).replace('\n',' ').strip()
            o+=f'- **{h}{"" if h[-1] in ".?!" else "."}** {x} [Open](#{a})\n'
        t=t.replace(m[0],o)
    h=md(t).replace('<table>','<table class="stack">')
    for _ in range(4):h=re.sub(r'<p>HOLD(\d+)X</p>|HOLD(\d+)X',lambda m:hold[int(m[1] or m[2])],h)
    h=terms(h)
    assert 'HOLD' not in h and '@@' not in h,pid
    bad=re.search(r'(?:^|\n|>)@(flow|end|html|q|say|note|warn|keys|tip|steps|refs|trick|trace|live|more|dry|tree|chain|graph|choose)\b[^<]*',h);assert not bad,(pid,bad and bad[0][:90])
    h=re.sub(r'<a href="(https?://[^"]+)"',r'<a target="_blank" rel="noopener" href="\1"',h)
    if pid=='glossary':h=re.sub(r'<button type="button" class="tm"[^>]*>(.*?)</button>',r'\1',h)
    ms='<span>Code in Python</span>'+''.join(f'<span>{esc(x)}</span>' for x in M.get('meta','').split(' ;; ') if x)
    OUT.joinpath(pid+'.html').write_text(f'<header class="ph"><div class="eb">{esc(WHERE[pid].replace(" / "," · ") or "Python")}</div><h1>{esc(M["title"])}</h1><p class="lead">{esc(M["lead"])}</p><div class="meta">{ms}</div></header>\n{h}\n')
    tx=re.sub(r'<script.*?</script>','',h,flags=re.S)
    return [html.unescape(re.sub('<[^>]+>','',x)) for x in re.findall(r'<h(?:[23]|4 class="lt"[^>]*)>(.*?)</h[234]>',h)],set(re.findall(r'href="#([\w-]+)"',h)),len(re.sub('<[^>]+>',' ',tx).split())
CODE=[x.strip('\n') for x in (SRC/'mock-code.txt').read_text().split('\n====\n')]
import helpers
HELP=helpers.BASE+helpers.NODES
TOPICS=[t['t'] for s in __import__('nav').NAVS['python']['sections'] for t in s.get('topics',[])]
def topic(pid):
    w=WHERE.get(pid,'').split(' / ')[0];return w if w in TOPICS else 'AI and ML' if w=='AI and ML coding' else "Arrays"
def labs():
    """problems.txt -> LABS. Every reference solution must pass its own tests, and every starter must fail them."""
    raw=text('problems')
    for part in re.split(r'^#### ',raw,flags=re.M)[1:]:
        head,rest=part.split('\n',1);i,t,lc,pat,lvl,mins,pg=[x.strip() for x in head.split('|')]
        S=dict(re.findall(r'^== (\w+)\n(.*?)(?=^== |\Z)',rest,flags=re.S|re.M));assert set(S)>={'task','hints','start','tests','sol'},(i,set(S))
        tests=[]
        for l in S['tests'].strip().splitlines():
            big=l.startswith('big: ');l=l[5:] if big else l
            e,op,x=re.match(r'(.*) (->|~>) (.*)$',l).groups();tests.append([e,op,x,int(big)])
        ns={};exec(HELP+S['sol'],ns)
        for e,op,x,b in tests:
            g,w=eval(e,ns),eval(x,ns)
            if op=='~>':N=lambda v:sorted(sorted(q) if isinstance(q,(list,tuple)) else q for q in v);g,w=N(g),N(w)
            if g!=w:raise SystemExit(f'{i}: {e} gave {str(g)[:200]}, wanted {str(w)[:200]}')
        assert pg in TITLES,pg
        LABS[i]=dict(id=i,t=t,lc=lc,pat=pat,lvl=lvl,tp=topic(pg),m=int(mins),pg=pg,task=markdown.markdown(S['task'],extensions=['fenced_code','tables']),hints=[mi(x) for x in S['hints'].strip().split('\n')],start=S['start'].strip('\n')+'\n',tests=tests,sol=S['sol'].strip('\n')+'\n',why=md(S.get('why','')),np=int('numpy' in S['sol']))
APP={};DRILLS=[]
def check(code,tests,big=True):
    ns={};exec(HELP+code,ns)
    for e,op,x,b in tests:
        if b and not big:continue
        g,w=eval(e,ns),eval(x,ns)
        if op=='~>':N=lambda v:sorted(sorted(q) if isinstance(q,(list,tuple)) else q for q in v);g,w=N(g),N(w)
        if g!=w:return f'{e} gave {str(g)[:200]}, wanted {str(w)[:200]}'
def approaches():
    """approaches.txt: every version of every solution must pass the tests of its problem."""
    for part in re.split(r'^#### ',text('approaches'),flags=re.M)[1:]:
        i,rest=part.split('\n',1);i=i.strip();L=LABS[i];head,*st=re.split(r'^=== ',rest,flags=re.M);out=[]
        L['ask']=[[mi(y.strip()) for y in x[5:].split(' | ')] for x in head.strip().splitlines()]
        for x in st:
            h,b=x.split('\n',1);n,t,sp=[y.strip() for y in h.split(' | ')];idea,*r=re.split(r'^---(\w+)\n',b,flags=re.M);D=dict(zip(r[::2],r[1::2]))
            code=L['sol'] if D['code'].strip()=='@sol' else D['code'].strip('\n')+'\n';last=x is st[-1]
            try:e=check(code,L['tests'],last)
            except Exception as ex:e=repr(ex)
            if e:raise SystemExit(f'{i} / {n}: {e}')
            assert last or 'next' in D,(i,n)
            out.append(dict(n=n,t=t,s=sp,i=md(idea.strip()),c=code,k=[mi(y) for y in D['count'].strip().splitlines()],q=mi(D['next'].strip()) if 'next' in D else ''))
            if last:L['sol']=code
        L['app']=out;L['np']=int('numpy' in out[-1]['c'])
    assert all('app' in x for x in LABS.values()),[i for i,x in LABS.items() if 'app' not in x]
def drills():
    import io,contextlib
    for part in re.split(r'^## ',text('drills'),flags=re.M)[1:]:
        h,b=part.split('\n',1);k,t,*tp=[x.strip() for x in h.split(' | ')];code,*r=re.split(r'^---(\w+)\n',b,flags=re.M);D={a:v.strip('\n') for a,v in zip(r[::2],r[1::2])};code=code.strip('\n')
        d=dict(id=k+'-'+re.sub(r'\W+','-',t.lower()).strip('-'),k=k,t=t,tp=tp[0] if tp else "Arrays",c=code,why=md(D['why']));assert d['tp'] in TOPICS,t;assert d['id'] not in {x['id'] for x in DRILLS},('two drills with one id',d['id'])
        if k=='predict':
            f=io.StringIO()
            with contextlib.redirect_stdout(f):q={};exec(HELP,q);exec(code,q)
            d['a']=f.getvalue().strip()
        if k=='cost':d['o']=[x.strip() for x in D['options'].split(';')];d['a']=D['answer'];assert d['a'] in d['o'],t
        if k in('bug','fill'):
            d['tests']=[[*re.match(r'(.*) (->|~>) (.*)$',l).groups(),0] for l in D['tests'].splitlines()]
            good=D['fix'] if k=='bug' else code.replace('____',D['answer']);e=check(good,d['tests']);assert not e,(t,e)
            d['a']=D['fix'] if k=='bug' else D['answer']
            if k=='bug':
                import signal
                def late(*_):raise TimeoutError
                signal.signal(signal.SIGALRM,late);signal.alarm(2)      # a bug may be an endless loop
                try:e=check(code,d['tests'])
                except Exception as x:e=repr(x)
                finally:signal.alarm(0)
                assert e,('no bug',t)
        if 'np.' in code+D.get('tests','')+D.get('answer',''):d['np']=1
        DRILLS.append(d)
def plain(h):return html.unescape(re.sub('<[^>]+>','',h))
def label(L):return L['t']+(f" (LeetCode {L['lc']})" if L['lc'] not in ('-','') else '')
def ladder(i):
    L=LABS[i];d=dict(id=i,t=L['t'],app=L['app'],why=L['why'])
    n=label(L)
    return f'<div class="lth"><h4 class="lt" data-src="{esc(n)}">{esc(n)}</h4><a href="#problems" data-lab="{i}">Solve it yourself</a></div><div class="lad" data-id="{i}"><script type="application/json">'+json.dumps(d,ensure_ascii=False).replace('</','<\\/')+'</script></div>'
def searchindex():
    """search.json: [kind, page, title, jump, other names, words in the text, problem id]. Kinds: 0 page, 1 section, 2 problem, 3 trick, 4 drill, 5 word."""
    import names;from terms import T;E=[];known=set(LABS)|set(TITLES)
    assert not (set(names.LC)|set(names.ALSO))-known,('names.py: unknown id',(set(names.LC)|set(names.ALSO))-known)
    norm=lambda s:re.sub(r'[^a-z0-9]+',' ',s.lower()).split();stem=lambda w:w[:-1] if len(w)>3 and re.search('[^s]s$',w) else w
    stop=set('a an and are as at be but by can for from has have if in into is it its no not of on one or so than that the then there they this to two use was what when which with you your'.split())
    def words(h,t=''):
        x=html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<script.*?</script>','',h,flags=re.S)));skip={stem(w) for w in norm(t)}
        return ' '.join(sorted({stem(w) for w in norm(x) if len(w)>1 and not w.isdigit() and w not in stop}-skip))
    where={}
    for p in TITLES:
        f=OUT/(p+'.html')
        if not f.exists():continue
        h=f.read_text();parts=re.split(r'(<h[23]>.*?</h[23]>)',h);lists=p.endswith('-tricks') and p not in('array-tricks','string-tricks') or p=='cheat-sheet'
        E.append([0,p,TITLES[p],'',names.ALSO.get(p,[]),words(parts[0],TITLES[p])])
        for a,c in zip(parts[1::2],parts[2::2]):
            t=plain(a)
            if not lists and t not in('The idea','Practise','Common mistakes'):E.append([1,p,t,t,[],words(c,t)])
            elif not lists:E[0 if 0 else next(i for i,x in enumerate(E) if x[0]==0 and x[1]==p)][5]+=' '+words(c)
        for m in re.findall(r'<div class="lad" data-id="(\w+)"',h):where.setdefault(m,p)
    for i,L in LABS.items():
        also=([names.LC[i]] if i in names.LC else [])+names.ALSO.get(i,[])+([f"LeetCode {L['lc']}"] if L['lc'] not in('','-') else [])+[i.replace('_',' ')]
        seen=[];[seen.append(a) for a in also if norm(a)!=norm(L['t']) and norm(a) not in map(norm,seen)]
        E.append([2,where.get(i,L['pg']),label(L),label(L) if i in where else '',seen,words(L['task']+' '+esc(L['sol'])+' '+L['pat'],L['t']),i])
    for p,h,b in TRICKS:E.append([3,p,plain(mi(h)),plain(mi(h)),[],words(md(b),h)])
    DP={topic(p):p for p in TITLES if p.endswith('drills')}
    for d in DRILLS:E.append([4,DP[d['tp']],d['t'],d['k']+' '+d['id'],[],words(esc(d['c'])+' '+d['why'],d['t'])])
    for _,n,x in T:E.append([5,'',n,x,[],''])
    (OUT/'search.json').write_text(json.dumps({'e':E},ensure_ascii=False,separators=(',',':')));print('search:',len(E),'entries',(OUT/'search.json').stat().st_size//1024,'KB')
if __name__=='__main__':
    import os
    if os.environ.get('PYTHONHASHSEED')!='0':os.environ['PYTHONHASHSEED']='0';os.execv(sys.executable,[sys.executable,*sys.argv])      # the same order of sets in every build
    import tracer;exec(HELP,HNS);HNS.update(ListNode=tracer.ListNode,TreeNode=tracer.TreeNode);labs();approaches();drills();bestruns();heads={};links={};tot=0
    order=sorted(SRC.glob('*.md'),key=lambda p:p.stem=='cheat-sheet' or p.stem.endswith('-tricks') and p.stem not in('array-tricks','string-tricks'))
    for p in order:
        assert p.stem in TITLES,p
        a,b,w=page(p);heads[p.stem]=a;links[p.stem]=b;tot+=w;print(f'{p.stem:16}{w}')
    for i in TITLES:
        if i not in heads:print('MISSING PAGE',i)
    searchindex()
    CACHE.write_text(json.dumps(RC))
    (OUT/'labs.json').write_text('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in LABS.values())+'\n]')
    (OUT/'runs.json').write_text('{\n'+',\n'.join(json.dumps(i)+':'+json.dumps(BYFILE[d] if isinstance(d,str) else d,ensure_ascii=False,separators=(',',':')) for i,d in RUNS.items())+'\n}')
    (OUT/'drills.json').write_text('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in DRILLS)+'\n]')
    for a,c in links.items():
        for x in c-set(TITLES):print('BROKEN LINK',a,'->',x)
    from collections import Counter
    print(sum(len(x['app']) for x in LABS.values()),'solutions',Counter(x['k'] for x in DRILLS));print(tot,'words',ntr[0],'dry runs',len(TRICKS),'tricks',len(LABS),'problems',Counter(x['lvl'] for x in LABS.values()),sum(x['m'] for x in LABS.values() if x['lvl']=='must'),'must minutes')
    import shell
