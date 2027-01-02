/* ================= array widgets ================= */
const tick=s=>esc(s).replace(/`([^`]+)`/g,'<code>$1</code>');
/* Dry run. Every value uses the same type size and every cell the same height. All variables keep their row from the first step to the last. */
const txt=v=>v.x!==undefined?v.x:v.m?v.s:v.d?'{'+v.d.map(x=>x[0]+': '+x[1]).join(', ')+'}':v.s?'{'+v.s.join(', ')+'}':'';
const drawArr=(k,v,old,st)=>{const P=(st.p&&st.p[k])||[],W=st.w&&st.w[k],n=v.a.length,past=P.filter(p=>p[1]===n).map(p=>p[0]),any=P.length>0;
const cell=(c,i,g)=>{const pt=g?past:P.filter(p=>p[1]===i).map(p=>p[0]),ch=!g&&old&&old.a&&old.a[i]!==undefined&&old.a[i]!==c;return `<div class="cl${W&&i>=W[0]&&i<=W[1]?' win':''}${pt.length?' pt':''}${ch?' chg':''}${g?' gh':''}"><small>${i}</small><span>${g?'':esc(c)}</span>${any?`<u>${esc(pt.join(' '))}</u>`:''}</div>`};
return `<div class="cls">${v.a.map((c,i)=>cell(c,i)).join('')+(past.length?cell('',n,1):'')||'<span class="nov">empty</span>'}</div>`};
const drawGrid=(k,v,old,st)=>`<div class="gr" style="grid-template-columns:repeat(${Math.max(...v.g.map(r=>r.length))},${Math.max(34,Math.max(...v.g.flat().map(c=>String(c).length))*8+12)}px)">${v.g.map((r,i)=>r.map((c,j)=>{const p=st.p&&st.p[k],on=p&&p.length===2&&p[0][1]===i&&p[1][1]===j,ch=old&&old.g&&old.g[i]&&old.g[i][j]!==undefined&&old.g[i][j]!==c;return `<span class="${ch?'chg':on?'pt':''}">${esc(c)}</span>`}).join('')).join('')}</div>`;
/* linked lists and trees inside a dry run */
const names2=z=>z&&z.length?`<p class="nn">${z.map(x=>`<b>${esc(x)}</b> = None`).join(', ')}</p>`:'';
const drawList=v=>v.n.map(r=>`<div class="lrow">${r.c.map(([x,l])=>`<span class="nd${l?' on':''}"><b>${esc(x)}</b><em>${esc(l)}</em></span><i></i>`).join('')}<span class="end">${esc(r.e)}</span></div>`).join('')+names2(v.z);
const gEdges=(v,X,Y,rw)=>v.e.map(([a,b],i)=>{const p=v.t[a],q=v.t[b],x1=X(p),y1=Y(p),x2=X(q),y2=Y(q),d=Math.hypot(x2-x1,y2-y1)||1,ux=(x2-x1)/d,uy=(y2-y1)/d,hit=(w)=>Math.min(Math.abs(ux)>.01?w/Math.abs(ux):1e9,Math.abs(uy)>.01?15/Math.abs(uy):1e9),s=hit(rw(p[2])),e=hit(rw(q[2]))+(v.d?2:0),ax=x2-ux*e,ay=y2-uy*e,tw=v.w[i];return `<path class="pl0" d="M${x1+ux*s} ${y1+uy*s}L${ax} ${ay}"/>${v.d?`<path class="gar" d="M${ax} ${ay}L${ax-ux*7-uy*4} ${ay-uy*7+ux*4}L${ax-ux*7+uy*4} ${ay-uy*7-ux*4}Z"/>`:''}${tw!==''?`<text class="gw" x="${(x1+x2)/2+uy*11}" y="${(y1+y2)/2-ux*11+4}">${esc(tw)}</text>`:''}`}).join('');
const drawTree=(v,o)=>{if(!v.t.length)return '<span class="nov">empty</span>'+names2(v.z);const cw=Math.max(...v.t.map(p=>p[2].length))*8+18,rw=x=>Math.max(15,x.length*4.2+8),lw=p=>Math.max(rw(p[2])+6,p[3].length*3.8+4),pad=Math.max(24,...v.t.map(p=>lw(p)-p[0]*Math.max(36,cw))),X=p=>pad+p[0]*Math.max(36,cw),Y=p=>20+p[1]*52,W=Math.max(...v.t.map(p=>X(p)+lw(p)))+2,H=Math.max(...v.t.map(Y))+34,old=new Map((o&&o.t||[]).map(p=>[p[0]+','+p[1],p[2]]));return `<div class="tw"><svg viewBox="0 0 ${W} ${H}" style="width:${W}px">${v.w?gEdges(v,X,Y,rw):v.e.map(([a,b])=>`<path class="pl0" d="M${X(v.t[a])} ${Y(v.t[a])}L${X(v.t[b])} ${Y(v.t[b])}"/>`).join('')}${v.t.map(p=>`<g class="tnode${(p.length>5?p[5]:p[3])?' on':p[4]?' path':''}"><rect x="${X(p)-rw(p[2])}" y="${Y(p)-15}" width="${2*rw(p[2])}" height="30" rx="15"/><text x="${X(p)}" y="${Y(p)+4.5}">${esc(p[2])}</text>${p[3]?`<text class="nl" x="${X(p)}" y="${Y(p)+28}">${esc(p[3])}</text>`:''}</g>`).join('')}</svg></div>`+names2(v.z)};
const IC={p:'<path d="M10 3.500 5.500 8l4.500 4.500"/>',n:'<path d="M6 3.500 10.500 8 6 12.500"/>',a:'<path d="M5.500 3.500v9l7-4.500z"/>',s:'<path d="M5.500 4v8M10.500 4v8"/>'},ic=k=>`<svg viewBox="0 0 16 16">${IC[k]}</svg>`;
const traces=art=>art.querySelectorAll('.w.tr').forEach((w,wi)=>{const D=JSON.parse(w.querySelector('script').textContent);let R=D.runs[0],i=0,tm=null,tab=false;
w.innerHTML=`<header><b>${esc(D.title)}</b><label for="tr${wi}">Input<select id="tr${wi}">${D.runs.map((r,j)=>`<option value="${j}">${esc(r.label)}</option>`).join('')}</select></label></header><div class="tcall"><code></code></div><div class="tsay" aria-live="polite"><p></p></div><div class="tg"><div class="tc">${hl(D.code,'python').split('\n').map((l,j)=>`<div data-l="${j+1}"><i>${j+1}</i>${l||' '}</div>`).join('')}</div><div class="ts"></div></div><div class="tbar"><button type="button" data-a="p" aria-label="Previous step">${ic('p')}</button><button type="button" data-a="n" class="go">Next ${ic('n')}</button><button type="button" data-a="a" aria-label="Play">${ic('a')}</button><input type="range" min="0" value="0" id="trr${wi}" aria-label="Step"><span class="tn0"></span><button type="button" data-a="t" aria-expanded="false">Table</button><button type="button" data-a="c">Copy</button></div><div class="tt" hidden></div>`;
const q=s=>w.querySelector(s),S=q('.ts'),say=q('.tsay p'),rg=q('.tbar input'),T=q('.tt');
const stop=()=>{clearInterval(tm);tm=null;const b=q('[data-a=a]');b.innerHTML=ic('a');b.setAttribute('aria-label','Play')};
let names=[];
const html=n=>{const st=R.steps[n],cur=Object.fromEntries(st.v),pv=n?Object.fromEntries(R.steps[n-1].v):null,last=n===R.steps.length-1;
return `<dl>${names.map(([k,ty])=>{const v=cur[k],o=pv&&pv[k];if(!v)return `<dt>${esc(k)}</dt><dd class="${ty}"><span class="nov">${R.steps.slice(0,n).some(q=>q.v.some(z=>z[0]===k))?"not used here":"not set yet"}</span></dd>`;if(v.n)return `<dt>${esc(k)}</dt><dd class="vb">${drawList(v)}</dd>`;if(v.t)return `<dt>${esc(k)}</dt><dd class="vb">${drawTree(v,o)}</dd>`;const sh=typeof v.s==='string'?`<small class="shp">${esc(v.s)}</small>`:'';if(v.m)return `<dt>${esc(k)}${sh}</dt><dd class="vb"><div class="gs">${v.m.map((g,i)=>`<div><small>[${i}]</small>${drawGrid('',{g},o&&o.m&&o.m[i]?{g:o.m[i]}:null,st)}</div>`).join('')}</div></dd>`;if(v.g)return `<dt>${esc(k)}${sh}</dt><dd class="vb">${drawGrid(k,v,o,st)}</dd>`;if(v.a)return `<dt>${esc(k)}${sh}</dt><dd class="vb">${drawArr(k,v,o,st)}</dd>`;const x=txt(v);return `<dt>${esc(k)}${sh}</dt><dd><span class="${pv&&(!o||txt(o)!==x)?'chg':''}">${esc(x)}</span></dd>`}).join('')}<dt class="rt">${R.res===null?'result':'returns'}</dt><dd class="rt">${last?`<span class="ok">${esc(R.res===null?'the list was changed in place':R.res)}</span>`:'<span class="nov">not yet</span>'}</dd></dl>`};
const draw=()=>{const st=R.steps[i];w.querySelectorAll('.tc .on').forEach(x=>x.classList.remove('on'));q(`.tc [data-l="${st.l}"]`).classList.add('on');say.innerHTML=tick(st.n);S.innerHTML=html(i);rg.max=R.steps.length-1;rg.value=i;q('.tn0').textContent=`${i+1} / ${R.steps.length}`;q('[data-a=p]').disabled=!i;q('[data-a=n]').disabled=i===R.steps.length-1};
/* reserve the tallest step, so that nothing below jumps while you step */
const fit=()=>{S.style.minHeight=say.parentElement.style.minHeight='';let a=0,c=0;R.steps.forEach((st,n)=>{S.innerHTML=html(n);a=Math.max(a,Math.ceil(S.getBoundingClientRect().height));say.innerHTML=tick(st.n);c=Math.max(c,Math.ceil(say.parentElement.getBoundingClientRect().height))});S.style.minHeight=a+'px';say.parentElement.style.minHeight=c+'px';draw()};
const pick=()=>{i=0;stop();names=[];const seen={};R.steps.forEach(s=>s.v.forEach(([k,v])=>{if(!seen[k]){seen[k]=1;names.push([k,v.a||v.g||v.n||v.t?'vb':''])}}));names.sort((a,b)=>(b[1]==='vb')-(a[1]==='vb'));q('.tcall code').textContent=R.call;q('[data-a=t]').hidden=!R.tab;if(!R.tab)tab=false;T.hidden=!tab;if(R.tab)T.innerHTML=`<table><thead><tr>${R.tab.c.map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${R.tab.r.map(r=>`<tr>${r.map(c=>`<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;fit()};
const mv=d=>{stop();i=Math.max(0,Math.min(R.steps.length-1,i+d));draw()};
w.addEventListener('input',e=>{if(e.target===rg){stop();i=+rg.value;draw()}});q('select').addEventListener('change',e=>{R=D.runs[+e.target.value];pick()});
w.addEventListener('click',async e=>{const b=e.target.closest('.tbar button');if(!b)return;const a=b.dataset.a;if(a==='p')mv(-1);if(a==='n')mv(1);
if(a==='a'){if(tm)return stop();if(i===R.steps.length-1)i=0;draw();b.innerHTML=ic('s');b.setAttribute('aria-label','Pause');tm=setInterval(()=>{if(!document.contains(w)||i>=R.steps.length-1)return stop();i++;draw()},1600)}
if(a==='t'){tab=!tab;T.hidden=!tab;b.setAttribute('aria-expanded',tab);b.classList.toggle('on',tab)}
if(a==='c'){try{await navigator.clipboard.writeText(D.code+'\n');b.textContent='Copied'}catch(x){b.textContent='Refused'}setTimeout(()=>b.textContent='Copy',1500)}});
w.addEventListener('keydown',e=>{if(/INPUT|SELECT/.test(e.target.tagName))return;if(e.key==='ArrowRight'){e.preventDefault();mv(1)}if(e.key==='ArrowLeft'){e.preventDefault();mv(-1)}});
let wd=0;const ro=new ResizeObserver(()=>{if(w.clientWidth!==wd){wd=w.clientWidth;fit()}});pick();wd=w.clientWidth;ro.observe(w);obs.push(ro)});

const ladders=art=>art.querySelectorAll('.lad').forEach(e=>ladderIn(e,JSON.parse(e.querySelector('script').textContent),false));

/* Python in the browser: Pyodide in a worker, so that an endless loop can be stopped */
const PYV='https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
const PYW=`let py;const boot=(async()=>{importScripts('${PYV}pyodide.js');py=await loadPyodide({indexURL:'${PYV}'});postMessage({k:'ready'})})().catch(e=>postMessage({k:'fail',e:String(e)}));
onmessage=async m=>{await boot;if(!py)return;const {code,tests,np}=m.data;try{if(np)await py.loadPackage('numpy');postMessage({k:'go'});py.globals.set('SRC',code);py.globals.set('TS',JSON.stringify(tests));postMessage({k:'done',r:await py.runPythonAsync(${JSON.stringify(`
import json, io, sys, time, traceback, copy
def _go():
    out = io.StringIO(); old = sys.stdout; sys.stdout = out; ns = {'__name__': 'solution'}
    exec('''__PYHELP__''', ns)
    def err():
        t, e, tb = sys.exc_info(); ln = [f.lineno for f in traceback.extract_tb(tb) if f.filename == 'solution.py']
        if isinstance(e, SyntaxError) and not ln: ln = [e.lineno]
        return f"{t.__name__}: {e}" + (f"  (line {ln[-1]} of your code)" if ln else "")
    try:
        try: exec(compile(SRC, 'solution.py', 'exec'), ns)
        except Exception: return json.dumps({'error': err(), 'out': out.getvalue()})
        res = []
        norm = lambda v: sorted(sorted(q) if isinstance(q, (list, tuple)) else q for q in v)
        for e, op, x, big in json.loads(TS):
            t = time.perf_counter(); want = eval(x, ns)
            try:
                got = eval(e, ns); ok = False
                try: ok = bool(norm(got) == norm(want) if op == '~>' else got == want)
                except Exception: ok = False
                g = repr(got)
            except Exception: ok, g = False, err()
            res.append([ok, g[:300], round((time.perf_counter() - t) * 1000, 1)])
        return json.dumps({'res': res, 'out': out.getvalue()[:3000]})
    finally: sys.stdout = old
_go()
`)})})}catch(e){postMessage({k:'done',r:JSON.stringify({error:String(e).slice(-600),out:''})})}}`;
let PY=null;const pyRun=(code,tests,np,say)=>new Promise(res=>{if(!PY){PY=new Worker(URL.createObjectURL(new Blob([PYW],{type:'text/javascript'})));PY.ok=false}
const w=PY;let t=null;const kill=r=>{clearTimeout(t);w.terminate();if(PY===w)PY=null;res(r)};say(w.ok?'Running your code…':'Starting Python. The first run downloads about 10 MB…');t=setTimeout(()=>kill({fail:'Python did not start within 60 seconds.'}),60000);
w.onerror=e=>kill({fail:e.message||'The Python worker could not start.'});
w.onmessage=m=>{const d=m.data;if(d.k==='ready')w.ok=true;if(d.k==='fail')kill({fail:d.e});if(d.k==='go'){say('Running your code…');clearTimeout(t);t=setTimeout(()=>kill({slow:1}),10000)}if(d.k==='done'){clearTimeout(t);res(JSON.parse(d.r))}};
w.postMessage({code,tests,np})});

const edKeys=(E,save,runIt)=>E.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key==='Enter'){e.preventDefault();runIt();return}const a=E.selectionStart,b=E.selectionEnd,v=E.value,ls=v.lastIndexOf('\n',a-1)+1;const put=(s,p,q=a,z=b)=>{e.preventDefault();E.setRangeText(s,q,z,'end');if(p!==undefined)E.setSelectionRange(p,p);save()};
if(e.key==='Escape')E.blur();else if(e.key==='Tab'&&e.shiftKey){const m=v.slice(ls).match(/^ {1,4}/);if(m)put('',Math.max(ls,a-m[0].length),ls,ls+m[0].length);else e.preventDefault()}else if(e.key==='Tab')put('    ');else if(e.key==='Enter'){const ln=v.slice(ls,a),ind=ln.match(/^ */)[0]+(/:\s*(#.*)?$/.test(ln)?'    ':'');put('\n'+ind)}else if(e.key==='Backspace'&&a===b&&a>ls&&/^ +$/.test(v.slice(ls,a))&&(a-ls)%4===0)put('',undefined,a-4,a)});
/* pattern spotting drill */
const pickUI=()=>{const r=$('pickUI'),Q=JSON.parse($('pickData').textContent),A=[...new Set(Q.map(q=>q.a))];let o=[...Q.keys()].sort(()=>Math.random()-.5),i=0,ok=0,ans=null;
const draw=()=>{if(i>=o.length){r.innerHTML=`<p class="big">${ok} of ${o.length}</p><p class="cap">Aim for 15 or more, each within 30 seconds. Read the clue table again for those you missed.</p><button class="btn on" type="button" data-a="again">Start again</button>`;return}const q=Q[o[i]];
r.innerHTML=`<div class="ivt"><span>Question ${i+1} of ${o.length}</span><span>${ok} right</span></div><div class="tn i" style="margin:10px 0 0"><p>${tick(q.q)}</p></div><div class="opts">${A.map(a=>`<button type="button" data-o="${esc(a)}"${ans?' disabled':''} class="${ans&&a===q.a?'ok':ans===a?'no':''}">${esc(a)}</button>`).join('')}</div>${ans?`<p class="cap"><b>${ans===q.a?'Right.':'The answer is '+esc(q.a)+'.'}</b> ${tick(q.w)}</p><button class="btn on" type="button" data-a="next">Next</button>`:''}`};
r.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.o&&!ans){ans=b.dataset.o;if(ans===Q[o[i]].a)ok++}else if(b.dataset.a==='next'){i++;ans=null}else if(b.dataset.a==='again'){i=ok=0;ans=null;o.sort(()=>Math.random()-.5)}else return;draw()};draw()};

/* how much work each Big O means */
const growUI=()=>{const r=$('growUI');r.innerHTML='<label for="gN">Length of the array, n: <b></b></label><input type="range" id="gN" min="1" max="7" step="0.1" value="5"><div class="bars"></div><p class="cap"></p>';const T=[['O(log n)',n=>Math.log2(n),'var(--tA)'],['O(n)',n=>n,'var(--tA)'],['O(n log n)',n=>n*Math.log2(n),'var(--bA)'],['O(n²)',n=>n*n,'var(--aA)'],['O(n³)',n=>n**3,'var(--cA)']];
const tm=s=>s<1e-3?'under 1 ms':s<1?Math.round(s*1e3)+' ms':s<90?s.toFixed(1)+' s':s<5400?Math.round(s/60)+' min':s<129600?(s/3600).toFixed(1)+' hours':s<3e7*1.5?Math.round(s/86400)+' days':s<3.15e10?Math.round(s/3.15e7).toLocaleString()+' years':'over 1,000 years';
const d=()=>{const n=Math.round(10**+$('gN').value);r.querySelector('label b').textContent=n.toLocaleString();r.querySelector('.bars').innerHTML=T.map(([l,f,c])=>{const s=f(n)/2e7,w=Math.max(1,Math.min(100,(Math.log10(s)+8)/14*100));return `<div><b>${l}</b><p><i style="width:${w*.62}%;background:${c}"></i>${tm(s)}</p></div>`}).join('');const q=n*n/2e7;r.querySelector('.cap').textContent=(q>10?'At this size O(n²) is too slow. You need O(n) or O(n log n).':'At this size O(n²) still finishes in time. Say so, then offer the faster one.')+' This assumes 20 million simple Python steps per second. Bars use a log scale: each equal step in length is ten times more time.'};r.oninput=d;d()};

/* code drills */
let DR=null;const drillUI=async()=>{const r=$('drillUI');r.innerHTML='<p class="cap">Loading drills…</p>';if(!DR){try{DR=await(await fetch(`pages/${LANG}/drills.json`)).json()}catch(e){r.innerHTML='<p class="cap">The drills could not be loaded. Reload the page to try again.</p>';return}}
if(!document.contains(r))return;const N={predict:'Predict',bug:'Fix the bug',fill:'Fill in',cost:'Count the cost'},TK={predict:'What does this print? Type the exact output.',bug:'This code has a mistake. Change it until all tests pass.',fill:'Write the code that belongs in the gap.',cost:'How much, in the worst case? n is the length of the input.'};
const TP=r.dataset.topic,ALL=DR;const key='pcd-drill'+LK,M=lsObj(key);let f=lsGet('pcd-drk')||'predict',at=DRAT;DRAT=null;if(!N[f]&&f!=='again')f='predict';
const DT=ALL.filter(d=>d.tp===TP);
const list=()=>f==='again'?DT.filter(d=>M[d.id]==='no'):DT.filter(d=>d.k===f);
const mark=(d,ok)=>{if(ok||M[d.id]!=='ok')M[d.id]=ok?'ok':'no';lsSet(key,JSON.stringify(M))};
const norm=s=>s.trim().split('\n').map(l=>l.trim().replace(/\s*,\s*/g,', ').replace(/\s+/g,' ').replace(/"/g,"'")).join('\n');
const tabs=()=>`<div class="dr-t" role="tablist">${Object.entries(N).map(([k,n])=>{const L=DT.filter(d=>d.k===k);return `<button type="button" role="tab" data-f="${k}" aria-selected="${k===f}"><b>${n}</b><span>${L.filter(d=>M[d.id]==='ok').length} of ${L.length}</span></button>`}).join('')}<button type="button" role="tab" data-f="again" aria-selected="${f==='again'}"><b>To repeat</b><span>${DT.filter(d=>M[d.id]==='no').length}</span></button></div>`;
const show=()=>{const L=list();if(!L.length){r.innerHTML=tabs()+'<p class="cap" style="padding:14px 0">Nothing to repeat. Drills you miss will appear here.</p>';return}
let d=L.find(q=>q.id===at)||L.find(q=>M[q.id]!=='ok')||L[0];at=d.id;const n=L.indexOf(d),code=`<pre data-lang="python"><code>${hl(d.c,'python').replace('____','<mark>____</mark>')}</code></pre>`;
r.innerHTML=tabs()+`<div class="drt"><b>${esc(d.t)}</b><span>${n+1} of ${L.length}${M[d.id]==='ok'?' · solved':''}</span></div><p class="cap" style="margin:0 0 8px">${TK[d.k]}</p>`+(d.k==='bug'?`<div id="drM"></div>`:code)+(d.k==='predict'?`<label class="ivl" for="drA">Output</label><textarea class="ed one" id="drA" spellcheck="false" autocapitalize="off" rows="1"></textarea>`:d.k==='fill'?`<label class="ivl" for="drA">Your code for the gap</label><textarea class="ed one" id="drA" spellcheck="false" autocapitalize="off" rows="1"></textarea>`:d.k==='cost'?`<div class="opts">${d.o.map(o=>`<button type="button" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div>`:'')+`<div class="ctl" style="margin-top:12px">${d.k==='cost'?'':`<button class="btn on" type="button" data-a="chk">${d.k==='bug'?'Run tests':'Check'}</button><button class="btn" type="button" data-a="give">Show the answer</button>`}<button class="btn" type="button" data-a="nxt">${n===L.length-1?'Back to the first':'Next drill'}</button></div><div id="drR" aria-live="polite"></div>`;
const R=$('drR'),A=$('drA');let E=null;const why=(ok,x='')=>{R.innerHTML=`<div class="res${ok?'':' no'}"><b>${ok?'Correct':'Not yet'}</b>${x.startsWith(' ')?`<span class="ui">${x}</span>`:x}</div>${ok?`<div class="lbt">${d.why}</div>`:''}`;const t=r.querySelector('.dr-t');t.outerHTML=tabs()};
const give=()=>{if(M[d.id]!=='ok')mark(d,false);R.innerHTML=(d.k==='bug'||d.k==='fill'?`<pre data-lang="python"><code>${hl(d.a,'python')}</code></pre>`:`<div class="out">${esc(d.a)}</div>`)+`<div class="lbt">${d.why}</div>`;r.querySelector('.dr-t').outerHTML=tabs()};
const chk=async()=>{if(d.k==='predict'){if(!A.value.trim())return A.focus();const ok=norm(A.value)===norm(d.a);mark(d,ok);return why(ok,ok?'':' Go through the code line by line, then try again.')}
const v=d.k==='bug'?E.value:A.value.trim();if(!v)return A.focus();if(d.k==='fill'&&norm(v)===norm(d.a)){mark(d,true);return why(true)}
const o=await pyRun(d.k==='bug'?v:d.c.replace('____',v),d.tests,d.np||0,s=>{R.innerHTML=`<p class="cap">${s}</p>`});if(!document.contains(R))return;
if(o.fail){R.innerHTML='<div class="res no"><b>Python could not start in this view.</b> Use “Show the answer” and compare it with yours.</div>';return}
if(o.slow){mark(d,false);return why(false,' The code did not stop. Does every loop move forward?')}if(o.error){mark(d,false);return why(false,' '+esc(o.error))}
const bad=o.res.findIndex(q=>!q[0]);mark(d,bad<0);why(bad<0,bad<0?'':`<br>${esc(d.tests[bad][0])}<br>Yours: ${esc(o.res[bad][1])}<br>Expected: ${esc(d.tests[bad][2])}`)};
if(d.k==='bug')E=edMount($('drM'),{id:'drE',val:d.c,label:'Code to repair',run:chk}).E;if(A)A.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();chk()}});
r.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.f){f=b.dataset.f;at=null;lsSet('pcd-drk',f);show()}else if(b.dataset.a==='chk')chk();else if(b.dataset.a==='give')give();else if(b.dataset.a==='nxt'){const q=list();at=q.length?q[(q.findIndex(x=>x.id===d.id)+1)%q.length].id:null;show()}else if(b.dataset.o&&!r.querySelector('.opts .ok')){const ok=b.dataset.o===d.a;mark(d,ok);b.classList.add(ok?'ok':'no');if(ok){why(true)}else why(false,' Count again: how often does each line run in total?')}}};
show()};
