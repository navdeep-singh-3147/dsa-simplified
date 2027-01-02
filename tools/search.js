/* ================= search: every name on the site, other names, page text; small typing mistakes are allowed ================= */
let IX=null,jump=null,sQ=0,DRAT=null;
const sNorm=s=>s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/neighbor/g,'neighbour').replace(/[^a-z0-9]+/g,' ').trim(),sStem=w=>w.length>3&&/[^s]s$/.test(w)?w.slice(0,-1):w,sTok=s=>sNorm(s).split(' ').filter(Boolean).map(sStem);
const SSTOP=new Set('a an and are do does for how i in is it me of on or show the to what when where which with'.split(' '));
const sLoad=async()=>{if(IX&&IX.l===LANG)return IX;let d;try{d=await(await fetch(`pages/${LANG}/search.json`)).json()}catch(e){return null}
const V=new Set(),E=d.e.map(([k,p,t,j,also,body,bid])=>{const pg=PAGES.find(x=>x.id===p)||{t:'',g:''},T=sTok(t),A=also.map(x=>[sNorm(x),sTok(x)]);const ctx=new Set([...sTok(pg.t),...sTok(pg.g||'')]);
const aw=new Set(A.flatMap(x=>x[1]));[...T,...aw].forEach(w=>V.add(w));
return {k,p,t,j,pg,bid,also:n=>also.find(x=>sNorm(x)===n)||n,n:sNorm(t),T,A,aw:[...aw],ctx,b:body?body.split(' '):[],g:sNorm(t).replace(/ /g,''),ag:A.map(x=>x[0].replace(/ /g,''))}});
E.forEach(e=>{e.bs=new Set(e.b)});const B=new Set(E.flatMap(e=>e.b));return IX={l:LANG,E,V:[...V],B,BL:[...B]}};
/* edits between two words: a swap of two letters counts as one */
const sDist=(a,b,m)=>{if(Math.abs(a.length-b.length)>m)return 9;let p2=null,p=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){const c=[i];for(let j=1;j<=b.length;j++){c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));if(p2&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])c[j]=Math.min(c[j],p2[j-2]+1)}p2=p;p=c}return p[b.length]};
const sWord=(e,w)=>{if(e.T.includes(w))return 10;if(e.aw.includes(w))return 8.5;if(w.length>1&&e.T.some(x=>x.startsWith(w)))return 7;if(w.length>1&&e.aw.some(x=>x.startsWith(w)))return 5.5;if(e.ctx.has(w))return 3;if(e.bs.has(w))return 1.5;return w.length>3&&e.b.some(x=>x.startsWith(w))?.8:0};
const sFind=(ix,q)=>{const n=sNorm(q);let W=sTok(q);const C=W.filter(w=>!SSTOP.has(w));if(C.length)W=C;if(!W.length)return {H:[],fix:''};const g=n.replace(/ /g,'');
const known=w=>ix.V.some(x=>x===w||x.startsWith(w))||ix.B.has(w)||(w.length>3&&ix.BL.some(x=>x.startsWith(w)))||ix.E.some(e=>e.g===g||e.ag.includes(g));let fix=false;
W=W.map(w=>{if(w.length<4||/^\d+$/.test(w)||known(w))return w;const m=w.length>6?2:1;let b=null,bd=m+1;for(const x of ix.V){const d=sDist(w,x,m);if(d<bd||d===bd&&b&&d<=m&&x[0]===w[0]&&b[0]!==w[0]){bd=d;b=x}}if(b){fix=true;return b}return w});
const fq=fix?W.join(' '):n,fg=fq.replace(/ /g,'');
const run=miss=>ix.E.map(e=>{let s=0,z=0,low=99;const whole=fg.length>2&&(e.g===fg||e.ag.includes(fg));for(const w of W){const v=sWord(e,w);if(!v&&!whole)z++;s+=v;low=Math.min(low,v)}if(z>miss)return null;s/=W.length;
const txt=low<2&&!whole;if(e.n===fq||e.g===fg)s+=14;else if(e.A.some(x=>x[0]===fq)||e.ag.includes(fg))s+=10;else if(e.n.startsWith(fq+' '))s+=7;else if((' '+e.n+' ').includes(' '+fq+' '))s+=5;else if(W.length>1&&e.A.some(x=>x[0].includes(fq)))s+=4;
s+=[2.5,.6,2,.4,0,0][e.k]-e.T.length*.08-z*4;return {e,s,txt}}).filter(Boolean).sort((a,b)=>a.txt-b.txt||b.s-a.s);
let H=run(0),near=false;if(!H.length&&W.length>1){H=run(W.length>3?2:1).filter(h=>h.s>1);near=true}
return {H:H.slice(0,30),fix:fix?W.join(' '):'',near}};
const sMark=(t,W)=>{let o=esc(t);const L=W.filter(w=>w.length>1).sort((a,b)=>b.length-a.length).map(w=>w.replace(/[^a-z0-9]/g,''));return L.length?o.replace(new RegExp(`\\b(${L.join('|')})`,'gi'),'<mark>$1</mark>'):o};
const sDraw=async()=>{const q=$('search').value.trim(),my=++sQ;if(q.length<2){$('nav').hidden=false;$('hits').innerHTML='';return}$('nav').hidden=true;const ix=await sLoad();if(my!==sQ)return;
if(!ix){$('hits').innerHTML='<p>The search could not be loaded. Reload the page to try again.</p>';return}
const {H,fix,near}=sFind(ix,q),W=fix?fix.split(' '):sTok(q);let sep=false;
$('hits').innerHTML=(fix?`<p>Showing results for <b>${esc(fix)}</b></p>`:near&&H.length?'<p>Nothing has all of these words. Closest matches:</p>':'')+(H.length?H.map(({e,txt})=>{let h='';if(txt&&!sep&&e.k!==5){sep=true;h='<p class="sx">In the text</p>'}
if(e.k===5)return h+`<div class="sdef"><b>${sMark(e.t,W)}</b>${esc(e.j)}</div>`;
const kind=['','','Problem','Trick','Drill'][e.k],via=!txt&&!W.every(w=>e.T.some(x=>x.startsWith(w)))&&e.A.find(x=>W.every(w=>x[1].some(y=>y.startsWith(w)))),where=e.k===0?(e.pg.g||'Page').replace(' / ',' · '):[kind,e.pg.t].filter(Boolean).join(' · ');
const at=e.k===2&&!e.j?`href="#problems" data-lab="${e.bid}"`:e.k===4?`href="#${e.p}" data-dr="${esc(e.j)}"`:`href="#${e.p}" data-h="${esc(e.j||'')}"`;
return h+`<a ${at}>${sMark(e.t,W)}<small>${via?'Also called: '+esc(e.also(via[0]))+' · ':''}${esc(where)}</small></a>`}).join(''):`<p>Nothing found for “${esc(q)}”. Try a shorter word or a LeetCode number.</p>`)};
$('search').addEventListener('input',sDraw);$('search').addEventListener('focus',()=>{sLoad()},{once:true});
$('search').addEventListener('keydown',e=>{const L=[...$('hits').querySelectorAll('a')];if(e.key==='Enter'&&L[0]){e.preventDefault();L[0].click()}else if(e.key==='ArrowDown'&&L[0]){e.preventDefault();L[0].focus()}else if(e.key==='Escape'){$('search').value='';sDraw()}});
$('hits').addEventListener('keydown',e=>{const L=[...$('hits').querySelectorAll('a')],i=L.indexOf(document.activeElement);if(e.key==='ArrowDown'){e.preventDefault();(L[i+1]||L[0]).focus()}else if(e.key==='ArrowUp'){e.preventDefault();(i>0?L[i-1]:$('search')).focus()}});
document.addEventListener('keydown',e=>{if(e.key==='/'&&!e.metaKey&&!e.ctrlKey&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)&&!document.activeElement.isContentEditable){e.preventDefault();setNav(true);$('search').focus();$('search').select()}});
$('hits').addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;if(innerWidth<1024)setNav(false);if(a.dataset.lab)return;const same=location.hash===a.getAttribute('href');if(a.dataset.dr){const [k,id]=a.dataset.dr.split(' ');store.set('pcd-drk',k);DRAT=id;if(same){e.preventDefault();route()}return}jump=a.dataset.h||null;if(same){e.preventDefault();land()}});
