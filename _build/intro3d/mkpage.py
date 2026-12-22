import re,shutil,os,html
R='/home/claude/rm-site/';O=R+'intro-3d/';os.makedirs(O,exist_ok=True)
s=open(R+'index.html',encoding='utf-8').read();svg=open(R+'logo.svg').read()
a=s.index('<div id="intro">');b=s.index('</script>',a)+9
new='''<div id="intro" data-svg="%s"><canvas></canvas><div class="tg">Mérida · Tulum</div><button class="sk" type="button">Saltar</button></div>
<script>
(function(){
 var d=document,el=d.getElementById('intro'),h=d.documentElement,ok=0,skip;
 function ready(){d.body.classList.add('ready')}
 function gone(){if(ok==2)return;ok=2;ready();h.classList.remove('lock');el.classList.add('out');setTimeout(function(){el.remove()},420)}
 if(matchMedia('(prefers-reduced-motion:reduce)').matches){el.remove();ready();return}
 h.classList.add('lock');
 var wait=setTimeout(function(){if(!ok)gone()},4500);
 var s=d.createElement('script');s.src='intro3d.js?v=2';s.onerror=gone;
 s.onload=function(){if(ok)return;ok=1;clearTimeout(wait);skip=RMIntro.play(el,gone);setTimeout(ready,2950)};
 d.head.appendChild(s);
 el.addEventListener('click',function(){skip?skip():gone()});
 d.addEventListener('keydown',function(e){if(e.key==='Escape'&&ok!=2)skip?skip():gone()});
})();
</script>'''%html.escape(svg,quote=True)
s=s[:a]+new+s[b:]
i=s.index('/* intro 3D: logo en capas */');j=s.index('body:not(.ready)',i)
s=s[:i]+'''/* intro 3D */
html.lock,html.lock body{overflow:hidden}
#intro{position:fixed;inset:0;z-index:100;background:#060c0a;overflow:hidden;cursor:pointer;transition:opacity .4s ease-out}
#intro.out{opacity:0;pointer-events:none}
#intro canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
#intro .tg{position:absolute;left:0;right:0;bottom:17%;text-align:center;font:600 clamp(14px,1.300vw,19px)/1 var(--w);letter-spacing:.6em;padding-left:.6em;text-transform:uppercase;color:#D6CBB2;opacity:0;transition:opacity .35s,letter-spacing .8s cubic-bezier(.2,.8,.2,1)}
#intro .tg.on{opacity:1;letter-spacing:.34em}
#intro .sk{position:absolute;right:14px;bottom:10px;min-height:44px;background:none;border:0;color:#e8e7e1aa;font:500 14px var(--w);padding:8px 12px;cursor:pointer}
'''+s[j:]
# continua el vuelo de la camara dentro de la foto
s=s.replace('transform:scale(1.08);animation:zoom 16s ease-out forwards','transform:scale(1.35);animation:zoom 3.2s cubic-bezier(.12,.8,.2,1) forwards',1)

import json
def fast(s,w=1600):
    s=re.sub(r'https://(rmdesarrollos\.com\.mx/wp-content/uploads/2024/09/)AEREA-2\.png',r'https://\1AEREA-2-2048x1536.png',s)
    s=re.sub(r'https://(rmdesarrollos\.com\.mx/wp-content/uploads/[^"\')\s?]+)',r'https://i0.wp.com/\1?w=%d&quality=80'%w,s)
    return re.sub(r'(https://static\.wixstatic\.com/media/[^"\')\s/]+\.(?:jpg|png))(?!/v1)',r'\1/v1/fit/w_%d,h_%d,q_80/foto.webp'%(w,w),s)
def rep(a,b):
    global s
    assert a in s,a[:80]
    s=s.replace(a,b,1)
RM='https://rmdesarrollos.com.mx/wp-content/uploads/2024/09/'
L='https://lulasanctuary.com/_next/image?url=%2Fimages%2Famenities%2F01-casa-club-trasera.jpg&w=1920&q=75'
PR=[('mina','M.I.N.A','Temozón Centro, Mérida',RM+'FACHADA-FRONTAL.png','76 departamentos en cuatro niveles, con locales comerciales en planta baja, coworking y alberca en la azotea.',['39 m²','44 m²','65 m²','Coworking','Alberca','Carga para autos eléctricos'],'M.I.N.A en Temozón'),
('parque-tixpehual','Parque Tixpehual','Mérida',RM+'TIXPEHUAL-01.jpg','Proyecto en venta en Mérida. Escríbanos y le mandamos la información disponible.',[],'Parque Tixpehual'),
('maria-tulum','María Tulum','Tulum',RM+'AEREA-2.png','Desarrollo en venta en Tulum, pensado para quien busca vivir o invertir en la Riviera Maya.',[],'María Tulum'),
('lula-sanctuary','Lula Sanctuary','Francisco Uh May, Tulum',L,'Terrenos residenciales dentro de un santuario natural, con casa club, albercas, cancha de pádel y centro holístico.',['Terrenos residenciales','Casa club','Pádel','Temazcal','Parques privados'],'Lula Sanctuary')]
import urllib.parse as up
# portada: pasan los cuatro proyectos
rep('<div class="bg" role="img" aria-label="María Tulum, render del proyecto"></div>','<div class="bg" aria-hidden="true">'+''.join('<i%s data-s="%s"%s></i>'%(' class="on"' if p[0]=='maria-tulum' else '',html.escape(p[3]),' style="background-image:url(\'%s\')"'%html.escape(p[3]) if p[0]=='maria-tulum' else '') for p in PR)+'</div>')
# proyectos a pantalla completa
a=s.index('<div class="pj">');b=s.index('</section>',a)+10
pan='</div>\n</section>\n<div class="full">'+''.join('<article class="fp"><div class="im"><img loading="lazy" decoding="async" src="%s" alt="%s"></div><div class="wrap"><p class="kick">%s</p><h3 class="cond"><span>%s</span></h3><p class="tx">%s</p>%s<div class="ac"><a class="btn" href="%s/">Ver proyecto</a><a class="btn line" target="_blank" rel="noopener" href="https://wa.me/529993154340?text=%s">Preguntar por WhatsApp</a></div></div></article>'%(html.escape(p[3]),p[1],p[2],p[1],p[4],('<ul>'+''.join('<li>%s</li>'%x for x in p[5])+'</ul>') if p[5] else '',p[0],up.quote('Hola, vi la página de RM Desarrollos y quiero información de %s.'%p[6])) for p in PR)+'<p class="nt">Imágenes de los proyectos con fines ilustrativos.</p></div>\n'
s=s[:a]+pan+s[b:]
rep('body:not(.ready) .hero .bg','body:not(.ready) .hero .bg i.on,body:not(.ready) .hero .bg')
rep('</style>',"""
.hero .bg{background:none}.hero .bg i{position:absolute;inset:0;background:center/cover;opacity:0;transition:opacity 1.4s ease}.hero .bg i.on{opacity:1;animation:dr 9s linear both}
@keyframes dr{from{transform:scale(1)}to{transform:scale(1.09)}}
.rail a{position:relative}.rail a:after{content:"";position:absolute;left:0;top:-1px;height:3px;width:100%;background:var(--cenote);transform:scaleX(0);transform-origin:left}.rail a.on:after{animation:rl 5.5s linear forwards}@keyframes rl{to{transform:none}}.rail a.on b{color:var(--marmol)}
@media(min-width:861px){.rail{padding-right:180px}}
.proj{padding-bottom:clamp(40px,5vw,70px)}
.fp{position:sticky;top:0;height:100svh;min-height:560px;overflow:hidden;display:flex;align-items:flex-end;background:var(--selva)}
.fp .im{position:absolute;inset:0}.fp .im img{width:100%;height:100%;object-fit:cover;transform:scale(1.14);transition:transform 2.2s cubic-bezier(.15,.75,.2,1)}.fp.in .im img{transform:none}
.fp:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0D191633 0%,#0D191600 30%,#0D1916b8 66%,#0D1916f2 100%)}
.fp .wrap{position:relative;z-index:2;width:100%;padding-bottom:clamp(96px,8vh,110px)}
.fp h3{font-size:clamp(64px,11.500vw,200px);overflow:hidden;padding-top:.09em}.fp h3 span{display:block;transform:translateY(105%);transition:transform .95s cubic-bezier(.2,.8,.2,1) .12s}.fp.in h3 span{transform:none}
.fp .kick{margin-bottom:8px;font-size:17px;color:var(--piedra);text-shadow:0 1px 14px #0D1916}.hero .in{width:100%}.fp .tx{max-width:600px;font-size:clamp(17px,1.400vw,20px);margin:18px 0 16px}
.fp ul{list-style:none;display:flex;flex-wrap:wrap;gap:8px 22px;margin-bottom:22px;font-weight:600;color:var(--marmol)}.fp .ac{display:flex;flex-wrap:wrap;gap:12px}
.fp .btn.line{background:#0D191666}.full .nt{position:relative;z-index:3;background:var(--selva);padding:16px clamp(18px,4vw,48px);font-size:14px;color:#e8e7e1aa}
.card img{filter:none}
@media(max-width:860px){.rail{padding-bottom:84px}.hero:after{background:linear-gradient(180deg,#0D191677 0%,#0D191622 14%,#0D1916b0 34%,#0D1916cc 60%,#0D1916 92%)}.fp .im{bottom:34%}.fp:after{background:linear-gradient(180deg,#0D191633 0%,#0D191600 26%,#0D1916 62%)}.fp .btn{flex:1 1 100%;justify-content:center}}
@media(prefers-reduced-motion:reduce){.fp h3 span,.fp .im img{transform:none}.rail a:after{display:none}}
</style>""")
a=s.index('/* proyectos */\nconst rows');b=s.index('/* quiz */',a)
s=s[:a]+"""/* portada y proyectos */
(function(){const bg=[...document.querySelectorAll('.hero .bg i')],rl=[...document.querySelectorAll('.rail a')];let c=2;
const go=i=>{const e=bg[i],p=()=>{c=i;bg.forEach((x,k)=>x.classList.toggle('on',k==i));rl.forEach((x,k)=>x.classList.toggle('on',k==i))};if(e.style.backgroundImage)return p();const m=new Image();m.onload=()=>{e.style.backgroundImage='url("'+e.dataset.s+'")';p()};m.src=e.dataset.s};
const run=()=>{rl[2].classList.add('on');if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>{if(!document.hidden&&scrollY<innerHeight)go((c+1)%4)},5500)};
const w=setInterval(()=>{if(document.body.classList.contains('ready')){clearInterval(w);run()}},200);
const o=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');o.unobserve(x.target)}}),{threshold:.3});document.querySelectorAll('.fp').forEach(x=>o.observe(x))})();

"""+s[b:]
s=fast(s)
for x in ['logo.svg','favicon.svg','aviso-de-privacidad/']:
    s=s.replace('href="%s"'%x,'href="../%s"'%x).replace('src="%s"'%x,'src="../%s"'%x)
open(O+'index.html','w',encoding='utf-8').write(s.replace("intro3d.js'","intro3d.js?v=3'"));shutil.copy('intro3d.js',O)
# paginas de proyecto: mismas, con fotos ligeras y el titulo corregido
for p in PR:
    q=open(R+p[0]+'/index.html',encoding='utf-8').read()
    q=fast(q)
    for x in ['logo.svg','favicon.svg','aviso-de-privacidad/']: q=q.replace('"../%s"'%x,'"../../%s"'%x)
    q=q.replace('</style>',"""
.hero .in{width:100%%;padding-inline:clamp(18px,4vw,48px)}.hero h1{font-size:clamp(60px,min(13vw,21vh),180px);padding-bottom:.06em}.hero h1 span:nth-child(2){font-size:%s;margin-top:.12em}
@media(min-width:761px){.hero:after{background:linear-gradient(180deg,#0D191699 0%%,#0D191611 26%%,#0D191699 66%%,#0D1916 100%%)}}
</style>"""%('.52em' if p[0]=='mina' else '1em'),1)
    os.makedirs(O+p[0],exist_ok=True);open(O+p[0]+'/index.html','w',encoding='utf-8').write(q)
