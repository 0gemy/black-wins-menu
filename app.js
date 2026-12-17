const $=s=>document.querySelector(s);
const fmt=n=>n.toLocaleString('en')+' ج';
const cart={}; // key -> {n,l,p,q}
const store=JSON.parse(localStorage.getItem('bw')||'{}');

/* one look only: the light cream theme, no toggle */
try{localStorage.removeItem('bw-theme')}catch(e){}
document.documentElement.dataset.theme='light';

/* render menu */
const menuEl=$('#menu'),catsEl=$('#cats');
const PH={pizza:"photo-1622880833523-7cf1c0bd4296",fatayer:"photo-1650142700227-ebd74e00d84e","fatir-sand":"photo-1665579479833-51cf6e4c6f23",sweet:"photo-1650330144213-e16d339a88f0","crepe-chicken":"photo-1535381987-2075e3077deb","crepe-meat":"photo-1535381987-2075e3077deb",mix:"photo-1535381987-2075e3077deb",shawarma:"photo-1665579479833-51cf6e4c6f23",arabic:"photo-1696950170773-db0bf33ca0ca",kilo:"photo-1767354063817-ad6d91d39478",fatta:"photo-1643995531740-01c3267fe2d9",syrian:"photo-1756137951022-93f3e83282e1",starters:"photo-1690965044177-f4870bdb22d9",sauces:"photo-1564115895589-c8c6bd1076f8","grill-chicken":"photo-1757961047502-0c0351ae7a48","grill-kofta":"photo-1764032754057-8a5fbfa8ea96","grill-meals":"photo-1767354063817-ad6d91d39478",offers:"photo-1677048547513-7701d262113e",rizo:"photo-1643995531740-01c3267fe2d9",tasweyat:"photo-1609722719705-11f7c7472b5c",extras:"photo-1690965044177-f4870bdb22d9"};
const phUrl=id=>PH[id]?`https://images.unsplash.com/${PH[id]}?auto=format&fit=crop&w=900&h=360&q=70`:'';
const esc=v=>String(v==null?'':v).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* bundled stand-in photo: used for any item with no photo of its own (bw_items.img).
   Swap the file, or upload per-item photos from the dashboard, no layout change needed. */
const ITEM_IMG='photos/item.jpg';
let cards=[],secs=[];
function orderMenu(list){const first=['grill-chicken','grill-kofta','grill-meals'];const keep=(list||[]).filter(s=>s.id!=='offers');
 const g=first.map(id=>keep.find(s=>s.id===id)).filter(Boolean);const rest=keep.filter(s=>!first.includes(s.id));return g.concat(rest);}
function buildMenu(list){
 const data=orderMenu((Array.isArray(list)&&list.length)?list:MENU);
 catsEl.innerHTML='';menuEl.innerHTML='';
 data.forEach(sec=>{
  const a=document.createElement('a');a.href='#'+sec.id;a.textContent=sec.title;a.dataset.id=sec.id;catsEl.appendChild(a);
  const s=document.createElement('section');s.className='sec';s.id=sec.id;
  const bnr=sec.banner||phUrl(sec.id);
  s.innerHTML=`${bnr?`<div class="banner" style="background-image:url(${esc(bnr)})">${sec.id.startsWith('grill')?'<span class="tag">تخصصنا</span>':''}<h2>${esc(sec.title)}</h2></div>`:`<h2>${esc(sec.title)}</h2>`}${sec.note?`<div class="note">${esc(sec.note)}</div>`:''}<div class="grid"></div>`;
  const g=s.querySelector('.grid');
  sec.items.forEach(it=>{
   const c=document.createElement('div');c.className='card hasimg '+(it.v.length===1&&!it.v[0].l?'single':'multi');
   const psrc=it.img||ITEM_IMG;
   c.innerHTML=`<img class="thumb" src="${esc(psrc)}" alt="${esc(it.n)}" tabindex="0" role="button" loading="lazy" decoding="async" onerror="this.closest('.card').classList.remove('hasimg');this.remove()"><div class="body"><div class="hd"><h3>${esc(it.n)}</h3>${it.d?`<div class="d">${esc(it.d)}</div>`:''}</div><div class="vars"></div></div>`;
   const vs=c.querySelector('.vars');
   it.v.forEach(v=>{
    const key=it.n+'|'+v.l;
    const row=document.createElement('div');row.className='var';
    row.innerHTML=`${v.l?`<span class="lbl">${esc(v.l)}</span>`:''}<span class="pr">${v.p} <small>ج</small></span><span class="ctl"></span>`;
    row._key=key;row._it={n:it.n,l:v.l,p:v.p};vs.appendChild(row);
   });
   g.appendChild(c);
  });
  menuEl.appendChild(s);
 });
 cards=[...document.querySelectorAll('.card')];indexCards();
 document.querySelectorAll('.card').forEach(c=>io.observe(c));
 secs=[...document.querySelectorAll('.sec')];
 refresh();spy();
}
/* order: grills first, no offers */
(function(){const first=['grill-chicken','grill-kofta','grill-meals'];const keep=MENU.filter(s=>s.id!=='offers');
const g=first.map(id=>keep.find(s=>s.id===id)).filter(Boolean);const rest=keep.filter(s=>!first.includes(s.id));MENU.splice(0,MENU.length,...g,...rest);})();
function drawCtl(row){
  const k=row._key,q=cart[k]?cart[k].q:0,ctl=row.querySelector('.ctl');
  ctl.innerHTML=q?`<div class="step"><button data-a="+" aria-label="زيادة">+</button><b>${q}</b><button data-a="-" aria-label="نقصان">−</button></div>`:`<button class="add" data-a="+" aria-label="إضافة"><span>+</span><i>إضافة</i></button>`;
}
function refresh(){document.querySelectorAll('.var').forEach(drawCtl);renderCart();try{localStorage.setItem('bw-cart',JSON.stringify(cart))}catch(e){}}
menuEl.addEventListener('click',e=>{
  const b=e.target.closest('button[data-a]');if(!b)return;
  const row=b.closest('.var');change(row._key,b.dataset.a==='+'?1:-1,row._it);
});
function change(key,d,it){
  const first=Object.keys(cart).length===0;
  if(!cart[key]){if(d<0)return;cart[key]={...it,q:0}}
  cart[key].q+=d;if(cart[key].q<=0)delete cart[key];
  if(d>0&&first)toast('تمت الإضافة للسلة');
  refresh();
  if(d>0){const f=$('#fab');f.classList.remove('bump');void f.offsetWidth;f.classList.add('bump')}
}

/* cart */
const count=()=>Object.values(cart).reduce((a,i)=>a+i.q,0);
const total=()=>Object.values(cart).reduce((a,i)=>a+i.q*i.p,0);
function renderCart(){
  const c=count(),t=total();
  $('#fab').hidden=c===0||$('#drawer').classList.contains('open');
  $('#fabCount').textContent=c;$('#fabTotal').textContent=fmt(t);
  const b=$('#cartBadge');b.hidden=c===0;b.textContent=c;
  $('#cartEmpty').hidden=c>0;$('#cartTools').hidden=c===0;$('#cartCount').textContent=c+' صنف';$('#checkout').hidden=c===0;
  $('#total').textContent=fmt(t);$('#sendBtn').disabled=c===0;
  const ul=$('#cartList');ul.innerHTML='';
  Object.entries(cart).forEach(([k,i])=>{
    const li=document.createElement('li');
    li.innerHTML=`<div class="nm">${i.n}${i.l?`<small>${i.l}</small>`:''}</div><div class="step"><button data-a="+">+</button><b>${i.q}</b><button data-a="-">−</button></div><div class="lp">${fmt(i.q*i.p)}</div><input class="inote" type="text" maxlength="80" placeholder="ملاحظة على الصنف (مثلا: من غير بصل)" aria-label="ملاحظة على الصنف"><button type="button" class="del" data-del="1" aria-label="حذف الصنف"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14M10 11v5M14 11v5"/></svg></button>`;
    li.querySelectorAll('button[data-a]').forEach(bt=>bt.onclick=()=>change(k,bt.dataset.a==='+'?1:-1,i));
    li.querySelector('.del').onclick=()=>{delete cart[k];refresh()};
    const ni=li.querySelector('.inote');ni.value=i.note||'';ni.oninput=()=>{i.note=ni.value.trim();try{localStorage.setItem('bw-cart',JSON.stringify(cart))}catch(e){}};
    ul.appendChild(li);
  });
}
function openDrawer(){$('#drawer').classList.add('open');$('#overlay').hidden=false;document.body.classList.add('lock');$('#drawer').setAttribute('aria-hidden','false');renderCart()}
function closeDrawer(){$('#drawer').classList.remove('open');$('#overlay').hidden=true;document.body.classList.remove('lock');$('#drawer').setAttribute('aria-hidden','true');renderCart()}
$('#fab').onclick=$('#cartBtn').onclick=openDrawer;
$('#closeDrawer').onclick=$('#overlay').onclick=closeDrawer;
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeDrawer()});

/* checkout form */
const val=n=>document.querySelector(`input[name=${n}]:checked`)?.value;
function syncMethod(){const d=val('method')==='delivery';$('#fAddrWrap').hidden=!d;$('#fPhoneWrap').hidden=!d}
const sv=()=>localStorage.setItem('bw',JSON.stringify(store));
document.querySelectorAll('input[name=method]').forEach(r=>r.onchange=()=>{store.method=r.value;sv();syncMethod()});
document.querySelectorAll('input[name=branch]').forEach(r=>r.onchange=()=>{store.branch=r.value;sv()});
(document.querySelector('input[name=method][value='+(store.method==='pickup'?'pickup':'delivery')+']')).checked=true;syncMethod();
if(store.branch&&BRANCHES[store.branch]){const bo=document.querySelector('input[name=branch][value='+store.branch+']');if(bo)bo.checked=true}
['fName','fPhone','fAddr','fNotes'].forEach(id=>{const el=$('#'+id);el.value=store[id]||'';el.addEventListener('input',()=>{store[id]=el.value;localStorage.setItem('bw',JSON.stringify(store))})});
$('#sendBtn').onclick=()=>{
  const err=(m,el)=>{const e=$('#err');e.textContent=m;e.hidden=!m;if(m){toast(m);document.querySelectorAll('.bad').forEach(x=>x.classList.remove('bad'));if(el){el.classList.add('bad');el.scrollIntoView({behavior:'smooth',block:'center'});if(el.focus&&el.tagName!=='DIV')setTimeout(()=>el.focus({preventScroll:true}),350)}else e.scrollIntoView({behavior:'smooth',block:'center'})}return !m};
  const br=val('branch'),me=val('method'),name=$('#fName').value.trim(),ph=$('#fPhone').value.trim(),ad=$('#fAddr').value.trim(),nt=$('#fNotes').value.trim();
  if(!Object.keys(cart).length)return err('السلة فاضية'),void 0;
  if(!br)return err('اختار الفرع',$('#branchSeg')),void 0;
  if(!me)return err('اختار توصيل أو استلام'),void 0;
  if(!name)return err('اكتب الاسم',$('#fName')),void 0;
  if(me==='delivery'){
    if(!ad)return err('اكتب العنوان',$('#fAddr')),void 0;
    if(!/^(\+?20|0)?1[0125]\d{8}$/.test(ph.replace(/[\s-]/g,'')))return err('اكتب رقم موبايل صحيح',$('#fPhone')),void 0;
  }
  document.querySelectorAll('.bad').forEach(x=>x.classList.remove('bad'));
  err('');
  const B=BRANCHES[br];
  const items=Object.values(cart);
  const lines=items.map((i,n)=>`${n+1}) ${i.n}${i.l?` (${i.l})`:''}\n    ${i.q} × ${i.p} = ${i.q*i.p} ج${i.note?`\n    ملاحظة: ${i.note}`:''}`);
  const msg=['*طلب جديد من موقع Black Wins*','──────────',`*الفرع:* ${B.name}`,`*الطريقة:* ${me==='delivery'?'توصيل':'استلام من الفرع'}`,`*الاسم:* ${name}`,...(ph?[`*الموبايل:* ${ph}`]:[]),...(me==='delivery'?[`*العنوان:* ${ad}`]:[]),'──────────',`*الطلب (${count()} صنف):*`,...lines,'──────────',`*الإجمالي: ${total()} ج*`,...(nt?['',`*ملاحظات عامة:* ${nt}`]:[])].join('\n');
  location.href=`https://wa.me/${B.wa}?text=${encodeURIComponent(msg)}`;
};

/* toast */
let tt;function toast(m){const t=$('#toast');t.textContent=m;t.classList.add('show');clearTimeout(tt);tt=setTimeout(()=>t.classList.remove('show'),1600)}

/* scroll: reveal + active category */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -40px'});
function spy(){
  let cur=secs[0];secs.forEach(s=>{if(!s.hidden&&s.getBoundingClientRect().top<160)cur=s});
  catsEl.querySelectorAll('a').forEach(a=>{const on=a.dataset.id===cur.id;if(on&&!a.classList.contains('on')){const r=a.getBoundingClientRect(),p=catsEl.getBoundingClientRect();catsEl.scrollTo({left:catsEl.scrollLeft+(r.left-p.left)-p.width/2+r.width/2,behavior:'smooth'})}a.classList.toggle('on',on)});
}
addEventListener('scroll',spy,{passive:true});spy();

/* sticky header: opaque once the artwork has scrolled past it */
(function(){
  const hb=$('#headbar'),bn=document.querySelector('.bw-banner');
  if(!hb||!bn)return;
  let lim=0;
  const calc=()=>{lim=bn.offsetTop+bn.offsetHeight-hb.offsetHeight};
  const sync=()=>{hb.classList.toggle('stuck',scrollY>lim+0.5)};
  calc();sync();
  addEventListener('scroll',sync,{passive:true});
  addEventListener('resize',()=>{calc();sync()},{passive:true});
  addEventListener('load',()=>{calc();sync()});
})();

/* preloader */
const hide=()=>setTimeout(()=>$('#preloader').classList.add('done'),900);
document.readyState==='complete'?hide():addEventListener('load',hide);
setTimeout(()=>$('#preloader').classList.add('done'),3500);
/* restore saved cart, validated against the current menu */
(function(){try{const saved=JSON.parse(localStorage.getItem('bw-cart')||'{}'),ok={};
MENU.forEach(sec=>sec.items.forEach(it=>it.v.forEach(v=>{ok[it.n+'|'+v.l]={n:it.n,l:v.l,p:v.p}})));
Object.keys(saved).forEach(k=>{const m=ok[k],q=parseInt(saved[k]&&saved[k].q,10);if(m&&q>0)cart[k]={...m,q:Math.min(q,99),note:String(saved[k].note||'').slice(0,80)}})}catch(e){}})();
refresh();

/* search */
const AR=t=>(t||'').toString().toLowerCase().replace(/[\u064B-\u065F\u0670\u0640]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/(.)\1+/g,'$1');
function lev(a,b){if(Math.abs(a.length-b.length)>1)return 9;const m=[];for(let i=0;i<=a.length;i++){m[i]=[i]}for(let j=0;j<=b.length;j++)m[0][j]=j;for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++)m[i][j]=Math.min(m[i-1][j]+1,m[i][j-1]+1,m[i-1][j-1]+(a[i-1]===b[j-1]?0:1));return m[a.length][b.length]}
function indexCards(){cards=[...document.querySelectorAll('.card')];
cards.forEach(c=>{const sec=c.closest('.sec');const t=c.querySelector('h3').textContent+' '+(c.querySelector('.d')?c.querySelector('.d').textContent:'')+' '+sec.querySelector('h2').textContent;c._h=AR(t);c._hn=c._h.replace(/\s/g,'');c._w=c._h.split(/\s+/)});}
function matches(c,q){const qn=AR(q).trim();if(!qn)return true;if(qn.length<2&&q.trim().length>=3)return false;
  if(qn.includes(' ')&&c._hn.includes(qn.replace(/\s/g,'')))return true;
  return qn.split(/\s+/).every(tk=>c._w.some(w=>w.startsWith(tk))||(tk.length>=4&&(c._hn.includes(tk)||c._w.some(w=>lev(tk,w)<=1||lev(tk,w.slice(0,tk.length))<=1))))}
const qEl=$('#q'),emptyEl=$('#noRes');
function runSearch(){const q=qEl.value;let any=false;
  document.querySelectorAll('.sec').forEach(sec=>{let n=0;sec.querySelectorAll('.card').forEach(c=>{const m=matches(c,q);c.hidden=!m;if(m){n++;c.classList.add('in')}});sec.hidden=n===0;if(n)any=true});
  emptyEl.hidden=any||!q.trim();$('#qClear').hidden=!q;
  document.body.classList.toggle('searching',!!q.trim());
  if(q.trim()){const sb=document.querySelector('.searchbar');const hb=$('#headbar'),cn=$('#catnav');const off=(hb?hb.offsetHeight:0)+(cn?cn.offsetHeight:0)+8;const y=sb.getBoundingClientRect().top+scrollY-off;if(Math.abs(scrollY-y)>2&&scrollY>y)window.scrollTo({top:y,behavior:'instant'})}}
qEl.addEventListener('input',runSearch);
$('#qClear').onclick=()=>{qEl.value='';runSearch();qEl.focus()};

qEl.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();runSearch();qEl.blur();const t=document.querySelector('.searchbar');if(t)t.scrollIntoView({block:'start'})}});
(function(){const m=$('#shareModal'),L='https://0gemy.github.io/black-wins-menu/';
const sb=$('#shareBtn'); if(sb) sb.onclick=()=>{m.hidden=false};$('#shareClose').onclick=()=>{m.hidden=true};m.addEventListener('click',e=>{if(e.target===m)m.hidden=true});
$('#copyLink').onclick=async()=>{const b=$('#copyLink');try{await navigator.clipboard.writeText(L)}catch(x){const t=document.createElement('input');t.value=L;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove()}b.textContent='تم النسخ ✓';setTimeout(()=>b.textContent='نسخ اللينك',1800)};})();

(function(){const m=$('#confirmModal');$('#clearBtn').onclick=()=>{m.hidden=false};$('#confirmNo').onclick=()=>{m.hidden=true};m.addEventListener('click',e=>{if(e.target===m)m.hidden=true});
$('#confirmYes').onclick=()=>{Object.keys(cart).forEach(k=>delete cart[k]);m.hidden=true;refresh();toast('تم مسح السلة')};})();

(function(){const b=$('#toTop'),f=$('#footer');addEventListener('scroll',()=>{const atF=f&&f.getBoundingClientRect().top<innerHeight-120;b.classList.toggle('show',scrollY>900&&!atF)},{passive:true});b.onclick=()=>scrollTo(0,0)})();

/* live menu from the dashboard database (falls back to the static menu above) */
async function loadRemoteMenu(){
 try{
  const h={apikey:BW.KEY,Authorization:'Bearer '+BW.KEY};
  const [rs,ri]=await Promise.all([
   fetch(BW.U+'/rest/v1/bw_sections?select=id,title,note,banner,sort&order=sort.asc',{headers:h}),
   fetch(BW.U+'/rest/v1/bw_items?select=section_id,name,descr,img,variants,sort&order=sort.asc',{headers:h})
  ]);
  if(!rs.ok||!ri.ok)return;
  const S=await rs.json(),I=await ri.json();
  if(!Array.isArray(S)||!S.length)return;
  const map=new Map(S.map(x=>[x.id,{id:x.id,title:x.title,note:x.note||'',banner:x.banner||'',items:[]}]));
  I.forEach(it=>{const sec=map.get(it.section_id);if(!sec)return;
   const vs=(it.variants||[]).map(v=>({l:v.l||'',p:+v.p||0})).filter(v=>v.p>0);
   if(!vs.length)return;
   sec.items.push({n:it.name,d:it.descr||'',img:it.img||'',v:vs});});
  const list=[...map.values()].filter(x=>x.items.length);
  const nItems=list.reduce((a,x)=>a+x.items.length,0);
  if(list.length>=5&&nItems>=50)buildMenu(list);
 }catch(e){}
}
/* image lightbox */
let lbEl=null;
function closeLb(){if(!lbEl)return;lbEl.classList.remove('on');document.documentElement.classList.remove('lbopen');}
function openLightbox(src,cap){
 if(!lbEl){
  lbEl=document.createElement('div');lbEl.id='lb';
  lbEl.setAttribute('role','dialog');lbEl.setAttribute('aria-modal','true');lbEl.setAttribute('aria-label','عرض الصورة');
  lbEl.innerHTML='<button id="lbX" type="button" aria-label="إغلاق">✕</button><figure><img alt=""><figcaption class="cap"></figcaption></figure>';
  lbEl.addEventListener('click',e=>{if(e.target===lbEl||e.target.closest('#lbX'))closeLb();});
  document.body.appendChild(lbEl);
 }
 const im=lbEl.querySelector('img'),cp=lbEl.querySelector('.cap');
 im.src=src;im.alt=cap||'';cp.textContent=cap||'';cp.hidden=!cap;
 lbEl.classList.add('on');document.documentElement.classList.add('lbopen');
}
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&lbEl&&lbEl.classList.contains('on')){closeLb();return;}
 if((e.key==='Enter'||e.key===' ')&&e.target&&e.target.classList&&e.target.classList.contains('thumb')){
  e.preventDefault();const h=e.target.closest('.card').querySelector('h3');openLightbox(e.target.src,h?h.textContent.trim():'');
 }
});
document.addEventListener('click',e=>{
 const t=e.target.closest&&e.target.closest('.card .thumb');
 if(t&&t.src){e.preventDefault();const h=t.closest('.card').querySelector('h3');openLightbox(t.src,h?h.textContent.trim():'');}
});
buildMenu();
loadRemoteMenu();
