import json,io
p='index.html'; s=open(p,encoding='utf-8').read()
EN=json.load(open('/tmp/en_dict.json',encoding='utf-8'))
js=json.dumps(EN,ensure_ascii=False,separators=(',',':'))

ENGINE = r'''
/* ================= i18n — عربي / English ================= */
const EN=''' + js + r''';
const EN_KEYS=Object.keys(EN).sort((a,b)=>b.length-a.length);
const AR_RE=/[\u0600-\u06FF]/;
const nrmTxt=s=>String(s).replace(/\s+/g,' ').trim();
let LANG='ar';try{LANG=localStorage.getItem('mt_lang')==='en'?'en':'ar'}catch(e){}
let MO=null;
const ORIG_T=new Map(),ORIG_A=new Map();
function trTxt(s){
  if(!s||!AR_RE.test(s))return s;
  const k=nrmTxt(s);
  if(Object.prototype.hasOwnProperty.call(EN,k))return EN[k];
  let out=k;
  for(let i=0;i<EN_KEYS.length;i++){const key=EN_KEYS[i];if(out.indexOf(key)>-1)out=out.split(key).join(EN[key]);}
  return out;
}
function trAttr(e){
  ['placeholder','title','aria-label','alt'].forEach(a=>{
    let v=null;try{v=e.getAttribute(a)}catch(x){}
    if(!v||!AR_RE.test(v))return;
    let m=ORIG_A.get(e);if(!m){m={};ORIG_A.set(e,m)}
    if(!(a in m))m[a]=v;
    try{e.setAttribute(a,trTxt(v))}catch(x){}
  });
}
function trNode(n){
  if(!n)return;
  if(n.nodeType===3){
    const p=n.parentNode&&n.parentNode.nodeName;
    if(p==='SCRIPT'||p==='STYLE'||p==='TEXTAREA')return;
    if(!n.nodeValue||!AR_RE.test(n.nodeValue))return;
    if(!ORIG_T.has(n))ORIG_T.set(n,n.nodeValue);
    n.nodeValue=trTxt(n.nodeValue);return;
  }
  if(n.nodeType!==1)return;
  const tag=n.nodeName;if(tag==='SCRIPT'||tag==='STYLE'||tag==='TEXTAREA')return;
  trAttr(n);
  let c=n.firstChild;while(c){trNode(c);c=c.nextSibling}
}
function untranslateAll(){
  try{ORIG_T.forEach((v,n)=>{try{if(n&&n.nodeValue!=null)n.nodeValue=v}catch(e){}});ORIG_T.clear()}catch(e){}
  try{ORIG_A.forEach((m,n)=>{Object.keys(m).forEach(a=>{try{n.setAttribute(a,m[a])}catch(e){}})});ORIG_A.clear()}catch(e){}
}
function startObs(){
  if(MO||LANG!=='en'||typeof MutationObserver==='undefined')return;
  MO=new MutationObserver(list=>{
    for(let i=0;i<list.length;i++){const an=list[i].addedNodes;for(let j=0;j<an.length;j++){try{trNode(an[j])}catch(e){}}}
  });
  MO.observe(document.body,{childList:true,subtree:true});
}
function stopObs(){if(MO){try{MO.disconnect()}catch(e){}MO=null}}
function rerenderSite(){
  [renderGrid,renderTabs,renderClients,renderHero,renderAccounts,renderBadges,renderLogo,renderFavicon,renderRibbon].forEach(f=>{try{if(typeof f==='function')f()}catch(e){}});
  try{if($('#admin')&&!$('#admin').hidden)renderAdmin()}catch(e){}
  try{if(typeof renderClientPreview==='function')renderClientPreview()}catch(e){}
}
function applyLangMeta(){
  const h=document.documentElement;
  h.setAttribute('lang',LANG==='en'?'en':'ar');
  h.setAttribute('dir',LANG==='en'?'ltr':'rtl');
  h.setAttribute('data-lang',LANG);
  const t=LANG==='en'?'التبديل إلى العربية':'Switch to English';
  const b=$('#langBtn');
  if(b){b.textContent=LANG==='en'?'ع':'EN';b.setAttribute('aria-label',t);b.setAttribute('title',t)}
  const ab=$('#langBtnAdmin');
  if(ab){ab.textContent=LANG==='en'?'ع':'EN';ab.setAttribute('title',t)}
  document.title=LANG==='en'?'MT | Graphic Designer':'MT | مصمم جرافيك';
}
function setLang(l){
  LANG=(l==='en')?'en':'ar';
  try{localStorage.setItem('mt_lang',LANG)}catch(e){}
  stopObs();
  if(LANG==='en'){rerenderSite();trNode(document.body);startObs()}
  else{rerenderSite();untranslateAll()}
  applyLangMeta();
}
window.__setLang=setLang;
'''
s=s.replace("const state=JSON.parse($('#data').textContent);","const state=JSON.parse($('#data').textContent);\n"+ENGINE,1)

# language button in the site header
old='<div class="nav-end"><div class="tmode"'
new='<div class="nav-end"><button class="langbtn" id="langBtn" type="button" aria-label="Switch to English" title="Switch to English">EN</button><div class="tmode"'
assert old in s; s=s.replace(old,new,1)

# css
css='''
/* ===== language switch ===== */
.langbtn{flex:none;display:inline-flex;align-items:center;justify-content:center;min-width:42px;height:34px;padding:0 11px;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:var(--text);font-family:inherit;font-size:12.5px;font-weight:800;line-height:1;cursor:pointer;letter-spacing:.03em;transition:border-color .2s,color .2s,background .2s}
.langbtn:hover{border-color:var(--accent);color:var(--accent)}
html[dir="ltr"] body{font-family:"thmanyah sans","Inter",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;letter-spacing:0}
html[dir="ltr"] .hero h1,html[dir="ltr"] h2,html[dir="ltr"] .sec-head b{letter-spacing:0}
@media(max-width:720px){.langbtn{height:32px;min-width:38px;font-size:12px;padding:0 9px}}
'''
s=s.replace("</style>",css+"</style>",1)

# admin footer language button
old2="  side.append(brand,nav,foot);"
new2='''  const langB=el('button','btn ghost',LANG==='en'?'ع':'EN');langB.type='button';langB.id='langBtnAdmin';
  langB.title=LANG==='en'?'التبديل إلى العربية':'Switch to English';
  langB.onclick=()=>setLang(LANG==='en'?'ar':'en');
  foot.append(langB);
  side.append(brand,nav,foot);'''
assert old2 in s; s=s.replace(old2,new2,1)

# boot hook
old3="\n  route();"
new3="\n  try{applyLangMeta();if(LANG==='en')setLang('en');const lb=$('#langBtn');if(lb)lb.addEventListener('click',()=>setLang(LANG==='en'?'ar':'en'))}catch(e){}\n  route();"
assert old3 in s; s=s.replace(old3,new3,1)

s=s.replace("el('div','dshver','v5.0')","el('div','dshver','v5.1')",1)
open(p,'w',encoding='utf-8').write(s)
print('injected; size',len(s))
