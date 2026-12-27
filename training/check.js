// Usage: serve the repo root on port 8765 (python3 -m http.server 8765), then: node training/check.js training/pares_01.tsv
// Checks training pairs (TSV: español<TAB>GLOSA) against the app: DILSE lookup, grammar rules, the rules engine.
const {chromium}=require('playwright');const fs=require('fs');
const file=process.argv[2];const out=process.argv[3]||require('path').join(__dirname,'informe.json');
const pairs=fs.readFileSync(file,'utf8').split('\n').map(l=>l.trim()).filter(l=>l&&!l.startsWith('#')).map(l=>{const [es,lse]=l.split('\t');return {es,lse}});
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({serviceWorkers:'block'})).newPage();
await p.route('https://cdn.jsdelivr.net/**',r=>r.abort());
await p.route('**/index.html',async r=>{const res=await r.fetch();let h=await res.text();
  h=h.replace("const norm=s=>","window.__X={get RT(){return RT},get IDX(){return IDX},norm:s=>norm(s),search:(...a)=>search(...a)};const norm=s=>");r.fulfill({response:res,body:h})});
await p.goto('http://localhost:8765/index.html');await p.waitForFunction(()=>/signos en el diccionario|Listo/.test(document.getElementById('st').textContent),null,{timeout:30000});
const OKLIST=fs.readFileSync(require('path').join(__dirname,'sin_signo_ok.txt'),'utf8').split('\n').filter(Boolean);
const res=await p.evaluate(([pairs,OKLIST])=>{const {RT,IDX,norm,search}=window.__X;
 const TIME=/^(AYER|HOY|MAÑANA|NOCHE|TARDE|ANOCHE|PASADO-MAÑANA|LUNES|MARTES|MIÉRCOLES|JUEVES|VIERNES|SÁBADO|DOMINGO|SEMANA|MES|AÑO|ANTES|DESPUÉS|AHORA|PRONTO|SIEMPRE|NUNCA|TODAVÍA|YA|PRÓXIMO|PASADO|MEDIODÍA|HORA)$/;
 const WH=/^(QUÉ|QUIÉN|DÓNDE|CUÁNDO|CÓMO|POR-QUÉ|CUÁNTO|CUÁNTA|CUÁNTOS|CUÁNTAS|CUÁL)$/;
 const OK_NOSIGN=new RegExp('^(\\d+|'+OKLIST.join('|')+')$');
 const isVerb=g=>/(AR|ER|IR|ÍR)$/.test(g)&&(g.length>3||g==='IR');
 return pairs.map(({es,lse})=>{
  const issues=[];const draft=RT.translate(es,IDX,[]);
  const byG=new Map();for(const x of draft.signos){const k=norm(x.glosa);if(!byG.has(k))byG.set(k,x)}
  const clauses=String(lse||'').split(',').map(c=>c.trim().split(/\s+/).filter(Boolean));
  const ids=[];
  for(const c of clauses)for(const t of c){
    const k=norm(t);let id=null;const d=byG.get(k);if(d&&d.id!=null)id=d.id;
    if(id==null){const m=t.match(/^NO-(.+)$/);if(m){const v=norm(m[1]);const n=IDX.find(x=>x.s&&norm(x.e)===v+' (#no '+v+')');if(n)id=n.id}}
    if(id==null&&!/^\d+$/.test(t)){try{const r=RT.translate(t.toLowerCase(),IDX,[]).signos.filter(x=>x.id!=null);if(r.length===1)id=r[0].id}catch{}}
    if(id==null){const k2=norm(t.replace(/-/g,' '));const h=search(t,5).find(x=>x.h===k||x.n===k)||IDX.find(x=>x.n===k2||x.h===k2);if(h)id=h.id}
    if(id==null&&/[A-ZÁÉÍÓÚÑ]{3}/.test(t)){const q=norm(t.replace(/-/g,' '));const re=new RegExp('\\(#[^)]*\\b'+q+'\\b[^)]*\\)');const h=IDX.find(x=>x.s&&re.test(x.n)&&x.c!=null)||IDX.find(x=>x.s&&re.test(x.n));if(h)id=h.id}
    if(id==null&&!OK_NOSIGN.test(t))issues.push('sin signo: '+t);
    if(id!=null)ids.push(id);
  }
  for(const c of clauses){
    const first=c.findIndex(t=>!TIME.test(t)&&t!=='SI');
    c.forEach((t,i)=>{if(/^(AYER|HOY|MAÑANA|NOCHE|LUNES|MARTES|MIÉRCOLES|JUEVES|VIERNES|SÁBADO|DOMINGO)$/.test(t)&&first>=0&&i>first)issues.push('tiempo no va primero: '+t)});
    c.forEach((t,i)=>{if(t==='NO'&&isVerb(c[i+1]||''))issues.push('NO antes del verbo: '+c[i+1])});
    if(c.includes('SI')&&c.filter(t=>t!=='ANTES')[0]!=='SI')issues.push('SI no va primero');
    if(/\?/.test(es)){const w=c.findIndex(t=>WH.test(t));if(w>=0&&w<c.length-1&&!c.slice(w+1).every(t=>WH.test(t)||t==='NO'))issues.push('pregunta no va al final: '+c[w])}
  }
  const dIds=new Set(draft.signos.map(x=>x.id).filter(x=>x!=null)),mIds=new Set(ids);
  const inter=[...mIds].filter(x=>dIds.has(x)).length,uni=new Set([...mIds,...dIds]).size;
  const agree=uni?inter/uni:1;
  return {es,lse,rules:draft.signos.map(x=>x.glosa).join(' '),agree:+agree.toFixed(2),issues};
 })},[pairs,OKLIST]);
fs.writeFileSync(out,JSON.stringify(res,null,1));
const bad=res.filter(r=>r.issues.length),low=res.filter(r=>!r.issues.length&&r.agree<0.5);
console.log(`pares ${res.length} · con problemas ${bad.length} · poco acuerdo con las reglas ${low.length} · acuerdo medio ${(res.reduce((a,r)=>a+r.agree,0)/res.length).toFixed(2)}`);
for(const r of bad)console.log('X',r.es,'|',r.lse,'|',r.issues.join('; '));
for(const r of low)console.log('?',r.es,'|',r.lse,'| reglas:',r.rules,'|',r.agree);
await b.close()})();
