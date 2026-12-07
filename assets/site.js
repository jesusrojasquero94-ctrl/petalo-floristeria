/* Pétalo — comportamiento compartido: menú, pétalos ambientales, cortina entre páginas y aparición al hacer scroll */
(function(){
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(window.gsap&&window.ScrollTrigger)gsap.registerPlugin(ScrollTrigger);
  var body=document.body;

  /* menú móvil */
  var menu=document.querySelector('.menu'),nav=document.querySelector('.nav nav');
  if(menu&&nav)menu.addEventListener('click',function(){var o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o);menu.textContent=o?'Cerrar':'Menú'});

  /* cortina con pétalos: entra al salir de la página y se retira al llegar */
  var cur=document.getElementById('curtain');
  if(cur){
    var cols=(body.dataset.petals||'#f6a9c0,#fbd3df,#e57d9f').split(',');
    for(var i=0;i<26;i++){var p=document.createElement('i');var s=10+Math.random()*28;p.style.cssText='--s:'+s+'px;--c:'+cols[i%cols.length]+';left:'+(Math.random()*100)+'%;top:'+(Math.random()*100)+'%;transform:rotate('+(Math.random()*360)+'deg)';cur.appendChild(p)}
    document.addEventListener('click',function(e){
      var a=e.target.closest('a');if(!a||reduce||e.metaKey||e.ctrlKey||e.shiftKey||a.target==='_blank')return;
      var u=new URL(a.href,location.href);
      if(u.origin!==location.origin||(u.pathname===location.pathname&&u.hash))return;
      if(a.getAttribute('href').charAt(0)==='#')return;
      e.preventDefault();cur.classList.add('in');setTimeout(function(){location.href=a.href},560);
    });
    addEventListener('pageshow',function(ev){if(ev.persisted){cur.classList.remove('in');cur.style.animation='none';cur.offsetHeight;cur.style.animation=''}});
  }

  /* pétalos ambientales (cada página elige sus colores con data-petals) */
  var cv=document.getElementById('petals');
  if(cv&&body.dataset.ambient!=='off'){
    var cx=cv.getContext('2d'),W=0,H=0,cols2=(body.dataset.petals||'#f6a9c0,#fbd3df,#e57d9f').split(',');
    var size=function(){var r=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*r;cv.height=H*r;cx.setTransform(r,0,0,r,0,0)};size();addEventListener('resize',size);
    var P=[];for(var k=0;k<(innerWidth<700?12:22);k++)P.push({x:Math.random()*innerWidth,y:Math.random()*innerHeight,s:6+Math.random()*9,r:Math.random()*6.28,vr:(Math.random()-.5)*.02,vy:.25+Math.random()*.5,ph:Math.random()*6.28,z:.45+Math.random()*.55,c:cols2[k%cols2.length]});
    var last=scrollY,sv=0,raf=0;
    var draw=function(t){cx.clearRect(0,0,W,H);var d=scrollY-last;last=scrollY;sv+=(d-sv)*.12;
      P.forEach(function(p){p.y+=p.vy*p.z-sv*.14*p.z;p.x+=Math.sin(t*.0006+p.ph)*.5*p.z;p.r+=p.vr;if(p.y>H+24){p.y=-24;p.x=Math.random()*W}if(p.y<-30)p.y=H+20;
        var s=p.s*p.z;cx.save();cx.translate(p.x,p.y);cx.rotate(p.r);cx.scale(1,.35+.65*Math.abs(Math.cos(t*.001+p.ph)));cx.globalAlpha=.35+.5*p.z;cx.fillStyle=p.c;
        cx.beginPath();cx.moveTo(0,-s);cx.bezierCurveTo(s*.8,-s*.55,s*.62,s*.6,0,s);cx.bezierCurveTo(-s*.62,s*.6,-s*.8,-s*.55,0,-s);cx.fill();cx.restore()});
      if(!reduce)raf=requestAnimationFrame(draw)};
    draw(0);
    document.addEventListener('visibilitychange',function(){cancelAnimationFrame(raf);if(!document.hidden&&!reduce)raf=requestAnimationFrame(draw)});
  }

  /* aparición al entrar en pantalla */
  var els=[].slice.call(document.querySelectorAll('.reveal'));
  if(window.gsap&&!reduce){els.forEach(function(el,i){gsap.to(el,{opacity:1,y:0,duration:1.1,ease:'expo.out',delay:(el.dataset.d||0)*1,scrollTrigger:window.ScrollTrigger?{trigger:el,start:'top 88%'}:undefined})})}
  else els.forEach(function(el){el.style.opacity=1;el.style.transform='none'});

  /* nav sólida al bajar en páginas interiores */
  var n=document.querySelector('.nav');if(n&&body.dataset.page!=='inicio'){var f=function(){n.classList.toggle('solid',scrollY>20)};f();addEventListener('scroll',f,{passive:true})}
})();
