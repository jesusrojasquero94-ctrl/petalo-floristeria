# Genera las páginas interiores con la misma cabecera, navegación y pie.
import os
import sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from head import head
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAV=[('../','Inicio','inicio'),('../coleccion/','Colección','coleccion'),('../arma-tu-ramo/','Arma tu ramo','arma'),('../nosotros/','Nosotros','nosotros'),('../pedidos/','Pedidos','pedidos')]
def page(slug,key,title,desc,petals,cur,css,body,js):
    HEAD=head('/'+slug+'/',title+' · Pétalo Atelier Floral',desc,'../')
    nav=''.join(f'<a href="{h}"{" aria-current=\"page\"" if k==key else ""}>{t}</a>' for h,t,k in NAV)
    html=f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{HEAD}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Manrope:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/site.css">
<style>
{css}
</style>
</head>
<body data-page="{key}" data-petals="{petals}">
<div id="curtain" style="--cur:{cur}" aria-hidden="true"></div>
<canvas id="petals" aria-hidden="true"></canvas>
<header class="nav">
  <a class="logo" href="../">pétalo<span>.</span></a>
  <nav aria-label="Principal">{nav}</nav>
  <a class="cta" href="../pedidos/">Pedir ahora</a>
  <button class="menu" aria-expanded="false" aria-label="Abrir menú">Menú</button>
</header>
<main>
{body}
</main>
<footer>
  <a class="logo" href="../" style="color:var(--ink)">pétalo<span>.</span></a>
  <nav aria-label="Pie"><a href="../coleccion/">Colección</a><a href="../arma-tu-ramo/">Arma tu ramo</a><a href="../nosotros/">Nosotros</a><a href="../pedidos/">Pedidos</a></nav>
  <span>Demo de diseño por <a href="https://qiuagency.com">QIU Agency</a> · Marca ficticia · Imágenes creadas con Higgsfield</span>
</footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="../assets/site.js"></script>
<script src="../assets/tienda.js" defer></script>
<script>
{{
{js}
}}
</script>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT,slug),exist_ok=True)
    open(os.path.join(ROOT,slug,'index.html'),'w').write(html)

# ---------------- Colección ----------------
COL_CSS='''.phead{background:linear-gradient(160deg,#fdf6f8,#f8e6ec 55%,#e6eef7)}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-top:34px}
.filters button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--line);background:rgba(255,255,255,.7);font:500 15px Manrope,sans-serif;color:var(--ink);cursor:pointer;transition:background .3s,color .3s}
.filters button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.card{position:relative;min-height:620px;border-radius:36px;overflow:hidden;background:var(--c);color:var(--k);padding:clamp(24px,3vw,40px);display:flex;flex-direction:column;isolation:isolate}
.card .gw{position:absolute;right:-4%;top:46%;translate:0 -50%;margin:0;font:300 clamp(110px,13vw,200px)/.8 'Cormorant Garamond',serif;opacity:.1;white-space:nowrap;pointer-events:none;z-index:-1}
.card img.b{position:absolute;right:-3%;bottom:-3%;height:80%;width:auto;max-width:none;filter:drop-shadow(0 34px 34px rgba(0,0,0,.24));transition:transform 1s cubic-bezier(.2,.8,.2,1);z-index:0}
.card:hover img.b{transform:translateY(-18px) rotate(-4deg) scale(1.04)}
.card img.h{position:absolute;width:var(--s);height:auto;opacity:.95;transition:transform 1.2s cubic-bezier(.2,.8,.2,1);filter:drop-shadow(0 10px 14px rgba(0,0,0,.2));z-index:1}
.card:hover img.h{transform:translate(var(--mx),var(--my)) rotate(40deg)}
.card .in{position:relative;z-index:2;max-width:46%}
.card small{display:flex;align-items:center;gap:10px;font-weight:700;font-size:13px;opacity:.85}
.card small i{width:30px;height:1px;background:currentColor}
.card h2{font-size:clamp(36px,3.6vw,58px);text-transform:uppercase;margin:16px 0 0;line-height:.9}
.card h2 em{display:block;text-transform:none;font-style:italic;font-size:.8em}
.card p{opacity:.86;margin:16px 0 0;font-size:15px}
.card .tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:14px}
.card .tags span{font-size:12px;font-weight:700;padding:4px 10px;border-radius:999px;background:rgba(255,255,255,.6);box-shadow:inset 0 0 0 1px rgba(43,27,36,.12)}
.card .bot{margin-top:auto;position:relative;z-index:2;display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.card .price{font:400 44px/1 'Cormorant Garamond',serif;margin-right:6px;white-space:nowrap}
.card .cta{background:var(--k);color:var(--c)}
.card .ghost{background:rgba(255,255,255,.6);color:var(--k);box-shadow:inset 0 0 0 1px rgba(43,27,36,.15)}
.card.hide{display:none}
.card:first-child{grid-column:1/-1;min-height:660px}
.card:first-child .in{max-width:44%}
.card:first-child img.b{right:6%;height:92%}
.card:first-child .bot{max-width:52%}
.more{text-align:center}
.more h2 em{font-style:italic;color:var(--rose)}
@media(max-width:900px){.grid{grid-template-columns:minmax(0,1fr)}.card{min-height:560px}.card .in,.card:first-child .in{max-width:58%}.card img.b,.card:first-child img.b{height:66%;right:-3%}.card:first-child .bot{max-width:none}}
@media(max-width:520px){.card .in{max-width:100%}.card img.b{height:48%;right:-8%}.card{min-height:640px}.card p{display:none}}'''
B=[('promesa','Promesa','Rosas y sortija','Una pregunta,','una promesa.','Doce rosas rojas y, en el centro, un estuche de terciopelo con su sortija. ¿Tienes tu anillo? Lo colocamos.',89,'#f1e3e2','#2e0f19',['amor','aniversario'],['estuche','rosa']),
   ('pasion','Pasión','Rosas eternas','Amor en plena','flor.','Una docena de rosas rojas de tallo largo, en papel marfil y cinta vino.',64,'#f3e7e5','#3a1d24',['amor','aniversario'],['rosa','rosa']),
   ('aurora','Aurora','Peonías','Suavidad en cada','pétalo.','Peonías rosadas, rosas de jardín y eucalipto, en papel marfil.',58,'#f6eef0','#3a2430',['cumpleanos','amor','celebracion'],['peonia','rosablanca']),
   ('solsticio','Solsticio','Girasoles','Luz de sol en cada','girasol.','Girasoles, margaritas y nube, envueltos en papel kraft con cinta dorada.',45,'#f5efe2','#3a2a10',['cumpleanos','agradecimiento','celebracion'],['girasol','girasol']),
   ('lavanda','Lavanda','Lavanda','Belleza en la','calma.','Lisianthus lila, anémonas blancas y espigas de lavanda.',52,'#efebf3','#2f2740',['agradecimiento','condolencias'],['lisianthus','anemona']),
   ('marea','Marea','Hortensias','Pureza en cada','flor.','Hortensias azules, rosas blancas y eucalipto con cinta celeste.',56,'#eef0ef','#28303a',['condolencias','agradecimiento'],['hortensia','rosablanca']),
   ('champan','Champán','Champán','Cada momento merece','flores.','Peonías y rosas color melocotón con cinta crema.',60,'#f5ece6','#3a221a',['aniversario','celebracion','cumpleanos'],['peonia','rosablanca'])]
TAG={'amor':'Amor','aniversario':'Aniversario','cumpleanos':'Cumpleaños','celebracion':'Celebración','agradecimiento':'Agradecimiento','condolencias':'Condolencias'}
cards=''
for i,(k,n,lab,t,em,d,p,c,ink,tags,hs) in enumerate(B):
    hh=''.join(f'<img class="h" src="../img/h-{h}.webp" alt="" width="260" height="260" loading="lazy" style="--s:{92 if j else 120}px;{"right:6%;top:8%" if j else "right:52%;top:30%"};--mx:{30 if j else -40}px;--my:{-20 if j else 30}px">' for j,h in enumerate(hs))
    cards+=f'''<article class="card reveal" data-d="{(i%2)*.12}" data-tags="{' '.join(tags)}" style="--c:{c};--k:{ink}">
  <p class="gw" aria-hidden="true">{n}</p>{hh}
  <img class="b" src="../img/{k}.webp" alt="Ramo {n}" width="900" height="1100" loading="lazy">
  <div class="in"><small><i></i>0{i+1} — {lab}</small><h2>{t}<em>{em}</em></h2><p>{d}</p><div class="tags">{''.join(f'<span>{TAG[x]}</span>' for x in tags)}</div></div>
  <div class="bot"><span class="price" data-price="{k}">${p}</span><button type="button" class="cta" data-add="{k}">Agregar al pedido</button><a class="ghost" href="../arma-tu-ramo/">Personalizar</a></div>
</article>
'''
COL_BODY=f'''<section class="phead"><div class="wrap">
  <p class="lab"><i></i>La colección</p>
  <h1 class="reveal">Siete ramos.<em>Siete universos.</em></h1>
  <p class="reveal" data-d=".1">Cada ramo tiene su color, su historia y su precio. Filtra por ocasión y pídelo para hoy.</p>
  <div class="filters reveal" data-d=".2" role="group" aria-label="Filtrar por ocasión">
    <button aria-pressed="true" data-f="">Todas</button>{''.join(f'<button aria-pressed="false" data-f="{k}">{v}</button>' for k,v in TAG.items())}
  </div>
</div></section>
<section class="band" style="padding-top:20px"><div class="wrap grid" id="grid">
{cards}</div>
<p class="sample" style="text-align:center;margin-top:18px">Entrega el mismo día en Caracas en pedidos antes de las 2:00 p. m. · Pago seguro en línea · Fotos creadas con Higgsfield</p></section>
<section class="band more"><div class="wrap"><h2 class="reveal">¿No encuentras el tuyo? <em>Ármalo tú.</em></h2><p class="mute reveal" data-d=".1" style="margin:18px auto 26px;max-width:40ch">Elige flor por flor, el color de la cinta y mira el total al instante.</p><a class="cta reveal" data-d=".2" href="../arma-tu-ramo/">Arma tu ramo</a></div></section>'''
COL_JS='''const fs=[...document.querySelectorAll('.filters button')],cs=[...document.querySelectorAll('.card')];
fs.forEach(b=>b.addEventListener('click',()=>{fs.forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;
  cs.forEach(c=>{const on=!f||c.dataset.tags.split(' ').includes(f);c.classList.toggle('hide',!on)});
  if(window.gsap)gsap.fromTo(cs.filter(c=>!c.classList.contains('hide')),{opacity:0,y:40,scale:.97},{opacity:1,y:0,scale:1,duration:.8,stagger:.08,ease:'expo.out'});
  if(window.ScrollTrigger)ScrollTrigger.refresh()}));
if(window.gsap&&!matchMedia('(prefers-reduced-motion: reduce)').matches){cs.forEach(c=>{gsap.fromTo(c.querySelector('img.b'),{yPercent:30,rotation:-10,scale:.8},{yPercent:0,rotation:0,scale:1,duration:1.4,ease:'expo.out',scrollTrigger:{trigger:c,start:'top 85%'}});
  gsap.fromTo(c.querySelectorAll('img.h'),{scale:0,rotation:-120},{scale:1,rotation:0,duration:1.2,ease:'back.out(1.7)',stagger:.12,delay:.3,scrollTrigger:{trigger:c,start:'top 85%'}})})}'''
page('coleccion','coleccion','Colección','Los ramos de Pétalo por ocasión: Promesa (rosas y sortija), rosas, peonías, girasoles, lavanda, hortensias y champán, con precio y entrega el mismo día.','#f6a9c0,#ff5c7f,#ffcf3a,#b9a2ff','#7a4560',COL_CSS,COL_BODY,COL_JS)

# ---------------- Arma tu ramo ----------------
ARMA_CSS='''.phead{background:linear-gradient(160deg,#f3eefb,#ece5f7 55%,#fbf4f6);padding-bottom:20px}
.build{overflow:hidden;padding-top:30px}
.bgrid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(32px,6vw,96px);align-items:center}
.stg{position:relative;aspect-ratio:4/5;max-height:82svh;margin:0 auto;width:100%;max-width:580px;border-radius:36px;background:radial-gradient(80% 70% at 50% 35%,#fff,#efe6f7 85%);box-shadow:0 40px 90px -40px rgba(80,50,120,.45),inset 0 0 0 1px var(--line);overflow:hidden}
.stg svg{position:absolute;inset:0;width:100%;height:100%}
#heads{position:absolute;inset:0}
#heads img{position:absolute;translate:-50% -50%;filter:drop-shadow(0 8px 10px rgba(60,30,40,.2))}
#bow{transform-origin:200px 352px;transform-box:view-box}
.total{position:absolute;left:24px;top:20px;font-size:14px;color:var(--mute);z-index:2}
.total b{display:block;font:400 42px/1 'Cormorant Garamond',serif;color:var(--ink);white-space:nowrap}
.empty{position:absolute;left:0;right:0;top:30%;text-align:center;font:italic 300 28px 'Cormorant Garamond',serif;color:var(--mute)}
.panel h2 em{font-style:italic;color:var(--rose)}
.panel>p{color:var(--mute);margin:14px 0 24px}
.chips{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:10px}
.chip{display:flex;align-items:center;gap:10px;min-height:58px;padding:6px 14px 6px 6px;border-radius:999px;background:rgba(255,255,255,.8);border:1px solid var(--line);color:var(--ink);font:500 15px Manrope,sans-serif;cursor:pointer;text-align:left;transition:transform .2s,border-color .2s}
.chip:hover{border-color:var(--rose);transform:translateY(-2px)}.chip:active{transform:scale(.95)}
.chip img{width:44px;height:44px;border-radius:50%;flex:none}
.chip span{margin-inline-start:auto;color:var(--mute);font-size:14px;white-space:nowrap}
.ribs{display:flex;align-items:center;gap:12px;margin:24px 0}
.ribs button{width:38px;height:38px;border-radius:50%;border:3px solid #fff;cursor:pointer;box-shadow:0 0 0 1px var(--line)}
.ribs button[aria-pressed=true]{box-shadow:0 0 0 2px var(--ink)}
.acts{display:flex;flex-wrap:wrap;gap:10px}
#bList{min-height:3.2em;font-size:15px}
.flyer{position:fixed;z-index:60;pointer-events:none;translate:-50% -50%;filter:drop-shadow(0 16px 20px rgba(60,30,40,.3))}
.puff{position:absolute;width:12px;height:16px;border-radius:50% 50% 50% 0;pointer-events:none;z-index:3}
@media(max-width:860px){.bgrid{grid-template-columns:minmax(0,1fr)}}'''
ARMA_BODY='''<section class="phead"><div class="wrap">
  <p class="lab"><i></i>Interactivo</p>
  <h1 class="reveal">Arma tu<em>ramo.</em></h1>
  <p class="reveal" data-d=".1">Toca una flor y mírala volar al ramo. Hasta nueve tallos; elige la cinta y átalo cuando te guste.</p>
</div></section>
<section class="band build"><div class="wrap bgrid">
  <div class="stg" id="stg">
    <div class="total">Total<b id="bTotal">$0</b></div>
    <svg viewBox="0 0 400 500" aria-hidden="true">
      <defs>
        <linearGradient id="pap" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fffdfb"/><stop offset=".5" stop-color="#f3ebe6"/><stop offset="1" stop-color="#e6dbd6"/></linearGradient>
        <linearGradient id="ribG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".12"/></linearGradient>
      </defs>
      <g id="leaves"></g>
      <path d="M64 214Q104 178 146 204Q200 168 254 204Q296 178 336 214L222 470Q200 482 178 470Z" fill="url(#pap)" stroke="rgba(0,0,0,.06)"/>
    </svg>
    <div id="heads"></div>
    <svg viewBox="0 0 400 500" aria-hidden="true" style="pointer-events:none">
      <path d="M96 276Q200 318 304 276L222 470Q200 482 178 470Z" fill="url(#pap)" stroke="rgba(0,0,0,.07)"/>
      <path d="M96 276Q200 318 304 276" fill="none" stroke="#fff" stroke-width="1.5" opacity=".9"/>
      <g id="bow"><g id="bowC"></g></g>
    </svg>
    <p class="empty" id="empty">Empieza con una flor</p>
  </div>
  <div class="panel">
    <h2>Flor por <em>flor.</em></h2>
    <p>Cada flor llega volando a su lugar. Prueba el ramo sorpresa para verlo armarse solo.</p>
    <div class="chips" id="chips"></div>
    <div class="ribs" role="group" aria-label="Color de cinta"><span class="mute">Cinta</span></div>
    <div class="acts"><button class="btn" id="surprise">Ramo sorpresa</button><button class="btn" id="undo">Deshacer</button><button class="btn" id="clear">Vaciar</button><button class="cta" id="tie">Atar con cinta</button></div>
    <p id="bList" class="mute" aria-live="polite"></p>
    <button class="ghost" id="order" disabled>Pedir este ramo</button>
    <p class="sample">Precios por tallo de ejemplo; la envoltura suma $12.</p>
  </div>
</div></section>'''
ARMA_JS=r'''const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,motion=!!window.gsap&&!reduce;
const ease=t=>1-Math.pow(1-t,3);
const OPT=[{k:'peonia',n:'Peonía',p:9,c:'#f6a9c0'},{k:'rosa',n:'Rosa roja',p:6,c:'#c2134a'},{k:'rosablanca',n:'Rosa blanca',p:6,c:'#fff4e0'},{k:'anemona',n:'Anémona',p:6,c:'#ffffff'},{k:'lisianthus',n:'Lisianthus',p:5,c:'#b9a2ff'},{k:'hortensia',n:'Hortensia',p:8,c:'#a9c1ea'},{k:'girasol',n:'Girasol',p:5,c:'#ffcf3a'}];
const RIB=[['Rubor','#f0a9bf'],['Vino','#8e1f3d'],['Lavanda','#b9a2e6'],['Celeste','#9fbde8'],['Oro','#d9a72e']];
const SL=[[50,35,36],[31,40,32],[69,40,32],[39,23,31],[61,23,31],[18,31,27],[82,31,27],[50,13,28],[50,50,29]];
$('#chips').innerHTML=OPT.map((o,i)=>`<button class="chip" data-o="${i}"><img src="../img/h-${o.k}.webp" alt="" width="44" height="44">${o.n}<span>$${o.p}</span></button>`).join('');
$('.ribs').insertAdjacentHTML('beforeend',RIB.map(([n,c],i)=>`<button style="background:${c}" aria-label="Cinta ${n}" aria-pressed="${i?'false':'true'}" data-r="${i}"></button>`).join(''));
$('#leaves').innerHTML=[-70,-50,50,70].map((a,i)=>`<g transform="translate(200 300) rotate(${a})"><path d="M0 0Q${i%2?8:-8} -110 0 -${200+(i%3)*14}" stroke="#6f8a66" stroke-width="2.5" fill="none"/>${[50,84,116,146,174,198].map((y,j)=>`<ellipse cx="${j%2?12:-12}" cy="${-y}" rx="${15-j}" ry="${11-j*.8}" fill="${j%2?'#a3b99a':'#86a07c'}" transform="rotate(${j%2?30:-30} ${j%2?12:-12} ${-y})"/>`).join('')}</g>`).join('');
let picks=[],tied=false,rib=0;
const stg=$('#stg'),headsEl=$('#heads'),bow=$('#bow');
function bowSVG(c){return `<path d="M200 352C156 316 124 344 146 366C160 378 186 362 200 352Z" fill="${c}"/><path d="M200 352C244 316 276 344 254 366C240 378 214 362 200 352Z" fill="${c}"/><path d="M196 356L166 440L178 434L186 448L204 362Z" fill="${c}"/><path d="M204 356L234 440L222 434L214 448L196 362Z" fill="${c}"/><rect x="190" y="342" width="20" height="20" rx="7" fill="${c}"/><path d="M200 352C156 316 124 344 146 366C160 378 186 362 200 352ZM200 352C244 316 276 344 254 366C240 378 214 362 200 352Z" fill="url(#ribG)"/>`}
function puff(xp,yp,col,n=12){if(reduce)return;for(let i=0;i<n;i++){const d=document.createElement('i');d.className='puff';d.style.cssText=`left:${xp}%;top:${yp}%;background:${col};box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)`;stg.appendChild(d);const a=Math.random()*6.28,r=40+Math.random()*90;
  const an=d.animate([{transform:'translate(-50%,-50%) rotate(0deg) scale(1)',opacity:1},{transform:`translate(calc(-50% + ${Math.cos(a)*r}px),calc(-50% + ${Math.sin(a)*r+30}px)) rotate(${Math.random()*540}deg) scale(.4)`,opacity:0}],{duration:900+Math.random()*500,easing:'cubic-bezier(.2,.8,.2,1)'});an.onfinish=()=>d.remove()}}
function headHTML(o,i){const [x,y,s]=SL[i];return `<img src="../img/h-${OPT[o].k}.webp" alt="" style="left:${x}%;top:${y}%;width:${s}%">`}
function setBow(k){bow.style.transform=`scale(${k}) rotate(${(1-k)*-25}deg)`;bow.style.opacity=k?1:0}
function refresh(){
  $('#bowC').innerHTML=bowSVG(RIB[rib][1]);$('#leaves').style.opacity=picks.length?1:0;$('#leaves').style.transition='opacity .6s';$('#empty').hidden=!!picks.length;
  const total=picks.length?12+picks.reduce((s,i)=>s+OPT[i].p,0):0;$('#bTotal').textContent='$'+total;
  const cnt={};picks.forEach(i=>cnt[OPT[i].n]=(cnt[OPT[i].n]||0)+1);
  $('#bList').textContent=picks.length?Object.entries(cnt).map(([n,c])=>`${c} ${n.toLowerCase()}`).join(', ')+` · ${picks.length}/9 tallos`+(tied?` · cinta ${RIB[rib][0].toLowerCase()}`:''):'Tu ramo está vacío.';
  $('#order').disabled=!picks.length;$('#tie').textContent=tied?'Desatar':'Atar con cinta';
}
function addFlower(o,fromEl){
  if(picks.length>=9){$('#bList').textContent='Llegaste a nueve tallos: ata el ramo o quita alguno.';return}
  const i=picks.length;picks.push(o);headsEl.insertAdjacentHTML('beforeend',headHTML(o,i));const im=headsEl.lastElementChild;refresh();
  if(!motion)return;
  const sr=stg.getBoundingClientRect(),[x,y,s]=SL[i],tx=sr.left+sr.width*x/100,ty=sr.top+sr.height*y/100,size=sr.width*s/100;
  const fr=(fromEl||stg).getBoundingClientRect(),fx=fr.left+fr.width/2,fy=fromEl?fr.top+fr.height/2:sr.top-80;
  im.style.opacity=0;
  const fl=document.createElement('img');fl.className='flyer';fl.src=im.src;fl.style.width=size+'px';document.body.appendChild(fl);
  const mx=(fx+tx)/2+(Math.random()-.5)*220,my=Math.min(fy,ty)-160-Math.random()*140,st={t:0};
  gsap.to(st,{t:1,duration:1,ease:'power2.inOut',onUpdate(){const t=st.t,ix=(1-t)*(1-t)*fx+2*(1-t)*t*mx+t*t*tx,iy=(1-t)*(1-t)*fy+2*(1-t)*t*my+t*t*ty;fl.style.left=ix+'px';fl.style.top=iy+'px';fl.style.transform=`rotate(${(1-t)*-540}deg) scale(${.35+.65*ease(t)})`},
    onComplete(){fl.remove();im.style.opacity=1;gsap.fromTo(im,{scale:1.25},{scale:1,duration:.6,ease:'elastic.out(1,.5)'});gsap.fromTo(stg,{rotation:-1.2},{rotation:0,duration:.8,ease:'elastic.out(1,.4)'});puff(x,y,OPT[o].c)}});
}
function rebuild(){headsEl.innerHTML=picks.map((o,i)=>headHTML(o,i)).join('');refresh();setBow(tied?1:0)}
$('#chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(b)addFlower(+b.dataset.o,b.querySelector('img'))});
$('.ribs').addEventListener('click',e=>{const b=e.target.closest('button[data-r]');if(!b)return;rib=+b.dataset.r;$$('.ribs button').forEach(x=>x.setAttribute('aria-pressed',x===b));refresh();if(tied&&motion)gsap.fromTo(bow,{scale:.6},{scale:1,duration:.7,ease:'elastic.out(1,.45)'})});
$('#undo').onclick=()=>{picks.pop();if(!picks.length)tied=false;rebuild()};
$('#clear').onclick=()=>{if(motion&&headsEl.children.length){setBow(0);gsap.to(headsEl.children,{y:-260,rotation:()=>Math.random()*360-180,opacity:0,duration:.6,stagger:.04,ease:'power2.in',onComplete(){picks=[];tied=false;rebuild()}})}else{picks=[];tied=false;rebuild()}};
$('#tie').onclick=()=>{if(!picks.length)return;tied=!tied;refresh();
  if(!motion){setBow(tied?1:0);return}
  if(tied){const st={k:0};gsap.to(st,{k:1,duration:.9,ease:'elastic.out(1,.5)',onUpdate(){setBow(st.k)}});puff(50,71,RIB[rib][1],24);gsap.fromTo(stg,{scale:.97},{scale:1,duration:.9,ease:'elastic.out(1,.4)'})}
  else{const st={k:1};gsap.to(st,{k:0,duration:.4,ease:'power2.in',onUpdate(){setBow(st.k)}})}};
$('#surprise').onclick=()=>{picks=[];tied=false;rebuild();const set=[0,2,4,0,3,5,1,0,4],chips=$$('.chip img');set.forEach((o,j)=>setTimeout(()=>addFlower(o,chips[o]),motion?j*220:0));setTimeout(()=>{if(!tied)$('#tie').click()},motion?set.length*220+1100:0)};
$('#order').onclick=()=>{location.href='../pedidos/?msg='+encodeURIComponent(`Ramo personalizado: ${$('#bList').textContent}. Total ${$('#bTotal').textContent}.`)};
refresh();setBow(0);
setTimeout(()=>$('#surprise').click(),motion?900:0);'''
page('arma-tu-ramo','arma','Arma tu ramo','Arma tu propio ramo flor por flor: elige peonías, rosas, girasoles o lavanda, el color de la cinta y pídelo para hoy.','#b9a2ff,#f6a9c0,#ffcf3a','#5a4785',ARMA_CSS,ARMA_BODY,ARMA_JS)

# ---------------- Nosotros ----------------
NOS_CSS='''.phead{background:linear-gradient(160deg,#fdf6f8,#f8e6ec 50%,#e6eef7)}
.phead .hb{position:absolute;right:max(4vw,10px);bottom:-6%;height:min(70%,520px);width:auto;filter:drop-shadow(0 30px 30px rgba(0,0,0,.18));z-index:1}
.story .wrap{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(32px,6vw,96px);align-items:end}
.story p.lede{font:300 clamp(30px,3.4vw,48px)/1.15 'Cormorant Garamond',serif;margin:0;text-wrap:pretty}
.story p.lede em{color:var(--rose)}
.facts{margin:0}
.facts div{display:flex;justify-content:space-between;gap:16px;padding:16px 0;border-bottom:1px solid var(--line)}
.facts dt{color:var(--mute)}.facts dd{margin:0;font-weight:700;white-space:nowrap}
.proc{position:relative;overflow:hidden;background:#fdf8f9}
.ribbon2{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.proc .wrap{position:relative;z-index:2}
.steps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(48px,8vw,120px) clamp(32px,8vw,140px);margin-top:clamp(48px,7vw,96px)}
.step:nth-child(even){margin-top:clamp(0px,10vw,140px)}
.step{background:rgba(253,248,249,.82);backdrop-filter:blur(3px);padding:10px 0}
.step small{display:block;color:var(--rose);font-weight:700;font-size:14px;margin-bottom:8px}
.step h3{font-size:clamp(32px,3.2vw,44px)}
.step p{color:var(--mute);max-width:36ch;margin:12px 0 0}
.vals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:40px}
.vals div{border-radius:28px;padding:28px;background:var(--c);color:var(--k);min-height:220px}
.vals h3{font-size:36px;margin-bottom:10px}
@media(max-width:820px){.story .wrap,.vals{grid-template-columns:minmax(0,1fr)}.phead .hb{display:none}}
@media(max-width:700px){.steps{grid-template-columns:minmax(0,1fr)}.step:nth-child(even){margin-top:0}}'''
NOS_BODY='''<section class="phead"><div class="wrap">
  <p class="lab"><i></i>Nosotros</p>
  <h1 class="reveal">Del jardín<em>a tu puerta.</em></h1>
  <p class="reveal" data-d=".1">Un atelier pequeño que compone cada ramo a mano, con flor de temporada y entrega el mismo día.</p>
</div><img class="hb reveal" data-d=".2" src="../img/champan.webp" alt="Ramo Champán" width="900" height="1057"></section>
<section class="band story"><div class="wrap">
  <p class="lede reveal">Trabajamos solo con flor de temporada, cortada la misma mañana y compuesta a mano. <em>Cada ramo es único</em>, como el momento al que acompaña.</p>
  <dl class="facts reveal" data-d=".1">
    <div><dt>Entrega</dt><dd>El mismo día</dd></div>
    <div><dt>Pedidos hasta</dt><dd>2:00 p. m.</dd></div>
    <div><dt>Flor</dt><dd>De temporada</dd></div>
    <div><dt>Envoltura</dt><dd>Papel y cinta de satén</dd></div>
  </dl>
</div></section>
<section class="band proc" id="proceso">
  <svg class="ribbon2" viewBox="0 0 1200 1100" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <defs><linearGradient id="sat2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e79ab3"/><stop offset=".25" stop-color="#fbd9e3"/><stop offset=".45" stop-color="#e48aa7"/><stop offset=".7" stop-color="#fde6ed"/><stop offset="1" stop-color="#d9789a"/></linearGradient></defs>
    <path class="rp" d="M-60 140C260 40 520 300 760 200S1280 120 1110 400 260 420 240 660 760 1000 1280 900" fill="none" stroke="url(#sat2)" stroke-width="30" stroke-linecap="round" opacity=".8"/>
    <path class="rp" d="M-60 140C260 40 520 300 760 200S1280 120 1110 400 260 420 240 660 760 1000 1280 900" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".6" transform="translate(0 -7)"/>
  </svg>
  <div class="wrap">
    <h2 class="reveal">Un ramo, en un solo día</h2>
    <div class="steps">
      <article class="step reveal"><small>Al amanecer</small><h3>Elegimos tallo por tallo</h3><p>Recibimos la flor recién cortada y apartamos solo la que está en su mejor punto.</p></article>
      <article class="step reveal" data-d=".1"><small>Por la mañana</small><h3>Componemos a mano</h3><p>Cada ramo se arma en espiral, mezclando texturas, alturas y follaje para que se vea vivo.</p></article>
      <article class="step reveal"><small>Antes del mediodía</small><h3>Atamos con satén</h3><p>Papel de algodón, cinta de satén y una tarjeta escrita a mano con tu mensaje.</p></article>
      <article class="step reveal" data-d=".1"><small>Por la tarde</small><h3>Lo entregamos fresco</h3><p>Viaja en agua y llega el mismo día, con consejos para que dure más en casa.</p></article>
    </div>
  </div>
</section>
<section class="band"><div class="wrap">
  <h2 class="reveal">Lo que nos importa</h2>
  <div class="vals">
    <div class="reveal" style="--c:#f3e7e5;--k:#3a1d24"><h3>Frescura</h3><p>Flor de temporada, cortada el mismo día. Si no está perfecta, no sale.</p></div>
    <div class="reveal" data-d=".1" style="--c:#efebf3;--k:#2f2740"><h3>Hecho a mano</h3><p>Ningún ramo es igual a otro: se compone para tu momento.</p></div>
    <div class="reveal" data-d=".2" style="--c:#f5efe2;--k:#3a2a10"><h3>Puntualidad</h3><p>Pedidos antes de las 2:00 p. m. llegan hoy mismo.</p></div>
  </div>
  <p style="margin-top:36px"><a class="cta" href="../coleccion/">Ver la colección</a></p>
</div></section>'''
NOS_JS='''if(window.gsap&&window.ScrollTrigger&&!matchMedia('(prefers-reduced-motion: reduce)').matches){const rp=[...document.querySelectorAll('.rp')];rp.forEach(p=>{const l=p.getTotalLength();p.style.strokeDasharray=l;p.style.strokeDashoffset=l});
gsap.to(rp,{strokeDashoffset:0,ease:'none',scrollTrigger:{trigger:'.proc',start:'top 80%',end:'bottom 70%',scrub:1}});
gsap.to('.phead .hb',{yPercent:-12,rotation:-4,ease:'none',scrollTrigger:{trigger:'.phead',start:'top top',end:'bottom top',scrub:true}})}'''
page('nosotros','nosotros','Nosotros','Conoce Pétalo: un atelier floral que compone cada ramo a mano con flor de temporada y lo entrega el mismo día.','#f6a9c0,#fbd3df,#e57d9f','#c4507a',NOS_CSS,NOS_BODY,NOS_JS)

# ---------------- Pedidos ----------------
PED_CSS='''.phead{background:linear-gradient(160deg,#fdf8f9,#eef2f8);padding-bottom:30px}
.ogrid{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.2fr);gap:clamp(32px,6vw,96px);align-items:start}
.info{margin:0}
.info div{display:grid;grid-template-columns:9em minmax(0,1fr);gap:12px;padding:14px 0;border-bottom:1px solid var(--line)}
.info dt{color:var(--mute)}.info dd{margin:0}
.steps{list-style:none;padding:0;margin:34px 0 0;display:grid;gap:18px;counter-reset:s}
.steps li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;align-items:start;counter-increment:s}
.steps li::before{content:counter(s);display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:#fff;box-shadow:inset 0 0 0 1px var(--line);font:400 24px/1 'Cormorant Garamond',serif}
.steps b{display:block;font:400 26px/1.1 'Cormorant Garamond',serif}
.steps span{color:var(--mute);font-size:15px}
.shop{background:rgba(255,255,255,.82);border:1px solid var(--line);border-radius:32px;padding:clamp(20px,3vw,34px);box-shadow:0 30px 80px -50px rgba(120,60,80,.4)}
.shop h2{font-size:clamp(34px,3.4vw,48px)}
.shop>p{color:var(--mute);margin:10px 0 22px}
.picks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.pk{display:grid;grid-template-rows:auto 1fr auto;gap:6px;padding:12px 12px 14px;border-radius:22px;background:var(--c);color:var(--k);text-align:left}
.pk img{width:100%;height:150px;object-fit:contain;filter:drop-shadow(0 14px 14px rgba(0,0,0,.16));transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.pk:hover img{transform:translateY(-6px) rotate(-3deg)}
.pk b{font:400 26px/1 'Cormorant Garamond',serif}
.pk .r{display:flex;align-items:center;justify-content:space-between;gap:8px}
.pk .r span{font:400 22px/1 'Cormorant Garamond',serif}
.pk button{min-height:40px;padding:0 14px;border-radius:999px;border:0;background:var(--k);color:#fff;font:700 13px Manrope,sans-serif;cursor:pointer}
.shop .go{display:flex;width:100%;margin-top:20px}
.custom{margin-top:18px;padding:18px;border-radius:22px;background:#f3eef7}
.custom p{margin:6px 0 14px;font:italic 400 20px/1.3 'Cormorant Garamond',serif}
.track{text-align:center}
.track p{max-width:52ch;margin:16px auto 0;color:var(--mute)}
.track ol{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;list-style:none;padding:0;margin:28px 0 0}
.track li{padding:10px 18px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1px var(--line);font-weight:700;font-size:14px}
@media(max-width:900px){.ogrid{grid-template-columns:minmax(0,1fr)}.picks{grid-template-columns:repeat(2,minmax(0,1fr))}}'''
PICKS=''.join(f'''<div class="pk" style="--c:{c};--k:{ink}"><img src="../img/{k}.webp" alt="Ramo {n}" width="900" height="1100" loading="lazy"><b>{n}</b><div class="r"><span data-price="{k}">${p}</span><button type="button" data-add="{k}" aria-label="Agregar {n}">Agregar</button></div></div>''' for (k,n,lab,t,em,d,p,c,ink,tags,hs) in B)
PED_BODY=f'''<section class="phead"><div class="wrap">
  <p class="lab"><i></i>Pedidos</p>
  <h1 class="reveal">Haz tu<em>pedido.</em></h1>
  <p class="reveal" data-d=".1">Elige tus flores, la fecha y el mensaje de la tarjeta. Pagas en línea y te avisamos cuando tu ramo va en camino.</p>
</div></section>
<section class="band" style="padding-top:20px"><div class="wrap ogrid">
  <div class="reveal">
    <dl class="info">
      <div><dt>Entregas</dt><dd>El mismo día en pedidos antes de las 2:00 p. m.</dd></div>
      <div><dt>Delivery</dt><dd id="pDel">Caracas · US$ 5</dd></div>
      <div><dt>Horario</dt><dd>Lunes a sábado, 8:00 a. m. a 7:00 p. m.</dd></div>
      <div><dt>Pago</dt><dd>Tarjeta, PayPal, Zelle, Pago Móvil o Binance</dd></div>
      <div><dt>WhatsApp</dt><dd><a id="pWa" href="#" target="_blank" rel="noopener">Escríbenos</a></dd></div>
    </dl>
    <ol class="steps">
      <li><div><b>Elige tus flores</b><span>Uno o varios ramos, para hoy o para la fecha que quieras.</span></div></li>
      <li><div><b>Escribe la tarjeta y paga</b><span>Eliges el horario, quién recibe y pagas en línea de forma segura.</span></div></li>
      <li><div><b>Sigue tu pedido</b><span>Te llega un enlace por correo: pago confirmado, armando tu ramo, en camino y entregado.</span></div></li>
    </ol>
  </div>
  <div class="shop reveal" data-d=".1">
    <h2>Tus flores</h2>
    <p>Toca «Agregar» en los ramos que quieras. Los ajustas en tu pedido antes de pagar.</p>
    <div class="custom" id="custom" hidden><span class="mute">Tu ramo personalizado</span><p id="customTxt"></p><a class="cta" id="customWa" href="#" target="_blank" rel="noopener">Pedirlo por WhatsApp</a></div>
    <div class="picks">{PICKS}</div>
    <button type="button" class="cta go" data-open-cart>Ver mi pedido y pagar</button>
  </div>
</div></section>
<section class="band track" id="seguir"><div class="wrap">
  <h2 class="reveal">¿Ya hiciste tu <em style="font-style:italic;color:var(--rose)">pedido?</em></h2>
  <p class="reveal" data-d=".1">Cuando pagas te enviamos un correo con el enlace de tu pedido. Ahí ves en qué va y, si el pago no pasó, puedes pagar de otra forma.</p>
  <ol class="reveal" data-d=".2"><li>Pago confirmado</li><li>Armando tu ramo</li><li>En camino</li><li>Entregado</li></ol>
  <p class="reveal" data-d=".25">¿No encuentras el correo? <a id="trackWa" href="#" target="_blank" rel="noopener">Escríbenos por WhatsApp</a> con tu número de pedido.</p>
</div></section>'''
PED_JS='''const $=s=>document.querySelector(s);
const q=new URLSearchParams(location.search),R={'Promesa':'promesa','Pasión':'pasion','Aurora':'aurora','Solsticio':'solsticio','Lavanda':'lavanda','Marea':'marea','Champán':'champan'};
const ramo=q.get('ramo'),msg=q.get('msg');
const wa=t=>window.Petalo&&Petalo.whatsapp(t)||'https://wa.me/584248831167?text='+encodeURIComponent(t);
function links(){$('#pWa').href=wa('Hola Pétalo, quiero hacer un pedido.');$('#trackWa').href=wa('Hola Pétalo, quiero saber de mi pedido PT-');
  const st=window.Petalo&&Petalo.settings();if(st&&st.zona)$('#pDel').textContent=st.zona+' · '+(Number(st.delivery)>0?'US$ '+st.delivery:'gratis')+' · o retiro en el atelier'}
document.addEventListener('petalo:tienda',links);links();
if(ramo&&R[ramo])addEventListener('load',()=>window.Petalo&&Petalo.add(R[ramo]));
if(msg){$('#custom').hidden=false;$('#customTxt').textContent=msg.slice(0,600);const go=()=>{$('#customWa').href=wa('Hola Pétalo, quiero este ramo: '+msg.slice(0,600))};go();document.addEventListener('petalo:tienda',go)}'''
page('pedidos','pedidos','Pedidos','Haz tu pedido en Pétalo: elige tu ramo, la fecha y el mensaje de la tarjeta, paga en línea y sigue tu entrega. El mismo día en pedidos antes de las 2:00 p. m.','#f6a9c0,#a9c1ea,#fbd3df','#2b1b24',PED_CSS,PED_BODY,PED_JS)
print('ok')
