#!/usr/bin/env python3
# Version 2 del sitio (carpeta /v2/). Lee los mismos datos que edita el panel. No toca la version anterior.
import os, json, re, html, urllib.parse as up
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); OUT=os.path.join(ROOT,'v2')
S=json.load(open(os.path.join(ROOT,'datos','sitio.json'),encoding='utf-8'))
D=os.path.join(ROOT,'datos','proyectos')
P=sorted([json.load(open(os.path.join(D,f),encoding='utf-8')) for f in os.listdir(D) if f.endswith('.json')],key=lambda j:j.get('orden',99))
h=lambda s:html.escape(str(s),quote=True)
WA,TEL,TXT,ADDR,MAIL=S['whatsapp'],S['telefono_tel'],S['telefono_texto'],S['direccion'],S['correo']
wa=lambda m:'https://wa.me/%s?text=%s'%(WA,up.quote(m))
RM='https://rmdesarrollos.com.mx/wp-content/uploads/2024/09/'
BASE='Hola, vi la página de RM Desarrollos y quiero información.'

def src(u,w):
    """La misma foto, en un tamano que cargue rapido."""
    if 'rmdesarrollos.com.mx/wp-content' in u:
        u2=u.replace('/AEREA-2.png','/AEREA-2-2048x1536.png')
        return 'https://i0.wp.com/'+u2.split('://',1)[1]+'?w=%d&quality=80'%w
    if 'static.wixstatic.com' in u and '/v1/' not in u: return u+'/v1/fit/w_%d,h_%d,q_80/foto.webp'%(w,w)
    if 'lulasanctuary.com/_next' in u:
        ok=[x for x in (640,828,1080,1200,1920) if x>=w] or [1920]
        return re.sub(r'w=\d+','w=%d'%ok[0],u)
    return u
def img(u,alt,w=1200,eager=False,cls=''):
    ss='' if src(u,600)==src(u,1200) else ' srcset="%s 640w, %s %dw"'%(h(src(u,640)),h(src(u,w)),w)
    sz=' sizes="(max-width:860px) 100vw, %dpx"'%w if ss else ''
    return '<img%s src="%s"%s%s alt="%s" %s decoding="async" data-o="%s" onerror="this.onerror=null;this.removeAttribute(\'srcset\');this.src=this.dataset.o">'%(
      ' class="%s"'%cls if cls else '',h(src(u,w)),ss,sz,h(alt),'fetchpriority="high"' if eager else 'loading="lazy"',h(u))
LOGO=open(os.path.join(ROOT,'logo.svg'),encoding='utf-8').read().replace('fill="#fff"','fill="currentColor"')
WAI='<svg class="wai" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.100L2 22l5-1.300A10 10 0 1 0 12 2zm5.200 14.200c-.2.6-1.300 1.200-1.800 1.200-.5.100-1 .2-3.300-.7-2.800-1.100-4.600-4-4.700-4.200-.1-.2-1.100-1.500-1.100-2.800s.7-2 1-2.300c.2-.3.500-.3.700-.3h.5c.2 0 .4 0 .6.500l.9 2.100c.1.200.1.400 0 .5l-.4.600c-.2.200-.3.400-.1.700.2.300.8 1.300 1.700 2.100 1.100 1 2 1.300 2.300 1.400.3.100.5.100.6-.1l.9-1.100c.2-.2.400-.2.600-.1l2 1c.3.100.5.200.5.400.1.100.1.600-.1 1.200z"/></svg>'
PLACE={'mina':'Temozón Centro, Mérida','parque-tixpehual':'Mérida','maria-tulum':'Tulum','lula-sanctuary':'Francisco Uh May, Tulum'}
place=lambda p:PLACE.get(p['slug'],p['mapa_texto'])

CSS=r'''
:root{--bg:#F3F4F1;--ink:#14231E;--soft:#50605A;--deep:#10201B;--acc:#0C6A61;--mar:#D6CBB2;--line:#14231e26;--f:'Red Hat Display',system-ui,sans-serif;--px:clamp(20px,4.500vw,72px);--sk:-14deg}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;scroll-padding-top:80px}
body{font:500 17px/1.550 var(--f);background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased;overflow-x:clip}
img,svg{display:block;max-width:100%}a{color:inherit;text-decoration:none}button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}ul{list-style:none}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.w{padding-inline:var(--px);max-width:1560px;margin-inline:auto}
h1,h2,h3{font-weight:600;letter-spacing:-.035em;line-height:1.020;text-wrap:balance}
h2{font-size:clamp(36px,5vw,76px)}h3{font-size:clamp(26px,2.600vw,40px)}
.sec{padding-block:clamp(72px,9vw,150px)}
.lead{font-size:clamp(18px,1.500vw,23px);line-height:1.450;color:var(--soft);max-width:56ch}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:12px 24px;background:var(--acc);color:#fff;font-weight:700;border-radius:4px;transition:background .2s}
.btn:hover{background:#084f48}.btn.o{background:none;color:inherit;box-shadow:inset 0 0 0 1.500px currentColor}.btn.o:hover{background:#14231e14}
.wai{width:20px;height:20px;flex:none}
.lk{font-weight:700;border-bottom:2px solid var(--acc);padding-bottom:2px}.lk:hover{color:var(--acc)}
.bts{display:flex;flex-wrap:wrap;gap:12px 14px;align-items:center}
/* cabecera */
.top{position:sticky;top:0;z-index:40;background:#f3f4f1f2}
.top .w{display:flex;align-items:center;justify-content:space-between;gap:24px;height:72px}
.brand svg{height:32px;width:auto}
.top nav{display:flex;gap:30px;font-size:16px;font-weight:600}.top nav a:hover{color:var(--acc)}
.top .btn{min-height:44px;padding:8px 18px;font-size:16px}
/* inicio */
.h0{padding-top:clamp(18px,3vw,44px)}
.h0 .t{display:grid;grid-template-columns:1.500fr 1fr;gap:24px 5vw;align-items:end;padding-bottom:clamp(22px,2.600vw,40px)}
.h0 h1{font-size:clamp(40px,6vw,96px)}
.h0 .t p{color:var(--soft);font-size:clamp(17px,1.350vw,20px);margin-bottom:20px;max-width:44ch}
.cuts{position:relative;overflow:hidden;height:clamp(330px,56svh,680px);background:var(--deep)}
.cuts .r{position:absolute;inset:0 -90px;display:flex;gap:8px;background:var(--bg)}
.cut{position:relative;flex:1 1 0;min-width:0;overflow:hidden;transform:skewX(var(--sk));transition:flex-grow .9s cubic-bezier(.2,.75,.15,1);background:#26372f}
.cut.on{flex-grow:4.600}
.cut .in{position:absolute;inset:0 -110px;transform:skewX(calc(var(--sk)*-1))}
.cut .in img{width:100%;height:100%;object-fit:cover}
.cut:not(.on) .in:after{content:"";position:absolute;inset:0;background:#10201b4d;transition:background .3s}.cut:not(.on):hover .in:after{background:#10201b14}
.tabs{display:grid;grid-template-columns:repeat(4,1fr)}
.tabs a{padding:20px 16px 22px 0;border-top:3px solid transparent;margin-top:-1px;color:var(--soft);transition:color .2s}
.tabs a b{display:block;font-size:clamp(18px,1.700vw,25px);letter-spacing:-.02em;line-height:1.150;color:inherit}
.tabs a small{font-size:15px}.tabs a.on{border-color:var(--acc);color:var(--ink)}.tabs a:hover{color:var(--ink)}
/* proyectos */
.pj{display:grid;grid-template-columns:1.450fr 1fr;gap:clamp(24px,5vw,88px);align-items:center;margin-top:clamp(56px,7vw,120px)}
.pj:nth-of-type(even){grid-template-columns:1fr 1.450fr}.pj:nth-of-type(even) .ph{order:2}
.pj .ph{display:block;aspect-ratio:3/2;overflow:hidden;background:#d9dcd6}.pj .ph img{width:100%;height:100%;object-fit:cover;transition:transform 1.200s cubic-bezier(.2,.7,.2,1)}.pj .ph:hover img{transform:scale(1.035)}
.pj h3{font-size:clamp(34px,4vw,62px)}.pj .pl{color:var(--acc);font-weight:700;margin-bottom:8px}.pj p.d{margin:16px 0 20px;color:var(--soft);max-width:46ch}
.fx{margin-bottom:26px;border-top:1px solid var(--line)}.fx li{padding:10px 0;border-bottom:1px solid var(--line);font-weight:600}
/* 360 */
.m3{background:var(--deep);color:#EEF0EB}.m3 .lead{color:#b9c4bd}
.m3 .g{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,6vw,110px);align-items:center;margin-top:clamp(36px,5vw,72px)}
.ring{position:relative;max-width:540px;width:100%;margin-inline:auto}.ring svg{width:100%;transform:rotate(-90deg)}
.ring path{fill:none;stroke:#ffffff2b;stroke-width:13;transition:stroke .4s;cursor:pointer}.ring path.on{stroke:var(--mar)}
.ring div{position:absolute;inset:20%;display:grid;place-content:center;text-align:center;font-size:clamp(22px,2.500vw,36px);font-weight:600;letter-spacing:-.03em;line-height:1.080}
.st button{display:flex;gap:18px;width:100%;text-align:left;padding:13px 0;border-bottom:1px solid #ffffff26;font-size:clamp(18px,1.600vw,23px);font-weight:600;color:#a3b0a9;transition:color .3s}.st span{width:1.200em;font-variant-numeric:tabular-nums}.st button.on,.st button:hover{color:#fff}.st button.on span{color:var(--mar)}
/* nosotros */
.ab{display:grid;grid-template-columns:1.300fr 1fr;gap:clamp(28px,6vw,110px);align-items:start}
.ab h2+.lead{margin-top:26px}.mv{display:grid;gap:30px}.mv h3{font-size:24px;letter-spacing:-.02em;margin-bottom:8px}.mv p{color:var(--soft)}
/* construidos */
.bl{display:grid;grid-template-columns:repeat(6,1fr);gap:34px 16px;margin-top:clamp(32px,4vw,60px)}
.bl figure{grid-column:span 2}.bl figure:nth-child(-n+2){grid-column:span 3}.bl img{width:100%;aspect-ratio:4/3;object-fit:cover}.bl figure:nth-child(-n+2) img{aspect-ratio:3/2}.bl figcaption{font-weight:700;font-size:19px;margin-top:10px}
.bch{margin-top:56px;padding-top:26px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:18px 40px;justify-content:space-between;align-items:center}.bch p{font-size:clamp(20px,2vw,28px);font-weight:600;letter-spacing:-.02em}
.brk{background:var(--mar)}.brk .w{display:grid;grid-template-columns:1.300fr 1fr;gap:26px 6vw;align-items:end}.brk p{margin-bottom:22px;max-width:44ch}.brk .btn{background:var(--deep)}
/* contacto */
.ct{display:grid;grid-template-columns:1fr 1.100fr;gap:clamp(36px,6vw,110px);align-items:start}
.ct dl{margin-top:34px;display:grid;gap:18px}.ct dt{color:var(--soft);font-size:16px}.ct dd{font-size:20px;font-weight:600}.ct dd a:hover{color:var(--acc)}
.qz{background:var(--deep);color:#EEF0EB;padding:clamp(24px,3vw,48px);min-height:440px}
.qz .bar{height:4px;background:#ffffff26;margin-bottom:28px}.qz .bar i{display:block;height:100%;background:var(--mar);transition:width .4s}
.qz h3{margin-bottom:20px}.qz .op{display:grid;gap:10px}.qz .op button{min-height:54px;text-align:left;padding:12px 18px;border:1.500px solid #ffffff40;border-radius:4px;font-weight:600;transition:.2s}.qz .op button:hover{background:var(--mar);border-color:var(--mar);color:var(--ink)}
.qz .bk{margin-top:18px;min-height:44px;color:#b9c4bd;text-decoration:underline;text-underline-offset:4px}.qz .ms{padding:16px 0;border-block:1px solid #ffffff30;margin-bottom:22px;color:#d6ddd8}.qz .btn{background:var(--mar);color:var(--ink)}
/* pagina de proyecto */
.ph1{display:grid;grid-template-columns:44% 1fr;min-height:min(calc(100svh - 72px),820px);overflow:hidden}
.ph1 .tx{padding:clamp(28px,4vw,64px) 0 clamp(28px,4vw,64px) max(var(--px),calc((100vw - 1560px)/2 + var(--px)));display:flex;flex-direction:column;justify-content:center;position:relative;z-index:2}
.ph1 h1{font-size:clamp(46px,6.200vw,100px)}.ph1 .pl{color:var(--acc);font-weight:700;margin-bottom:14px}.ph1 .lead{margin:20px 0 28px;max-width:40ch}
.ph1 .pic{position:relative;overflow:hidden;transform:skewX(var(--sk));margin:0 -120px 0 60px;background:#26372f}.ph1 .pic img{position:absolute;top:0;left:-110px;width:calc(100% + 110px);max-width:none;height:100%;object-fit:cover;transform:skewX(calc(var(--sk)*-1))}
.nu{display:grid;grid-template-columns:repeat(4,1fr);border-block:1px solid var(--line)}.nu div{padding:26px 16px 26px 0}.nu b{display:block;font-size:clamp(38px,4.600vw,72px);line-height:1;letter-spacing:-.04em;font-weight:600}.nu span{color:var(--soft)}
.ga{display:grid;grid-template-columns:repeat(2,1fr);gap:28px 16px;margin-top:44px}.ga figure:first-child:nth-last-child(odd){grid-column:1/-1}.ga button,.pn button{display:block;width:100%;cursor:zoom-in}.ga img{width:100%;aspect-ratio:3/2;object-fit:cover}.ga figure:first-child:nth-last-child(odd) img{aspect-ratio:2/1}figcaption{margin-top:9px;color:var(--soft);font-weight:600}
.ty{background:#E6E9E3}.ty .g{display:grid;grid-template-columns:1fr 1.700fr;gap:clamp(24px,5vw,80px);align-items:center;margin-top:40px}.ty .tb button{display:flex;justify-content:space-between;align-items:baseline;width:100%;padding:18px 0;border-bottom:1px solid var(--line);font-weight:600;font-size:clamp(22px,2.200vw,32px);letter-spacing:-.02em;color:#5d6b65}.ty .tb button.on{color:var(--ink);box-shadow:inset 0 -3px var(--acc)}.ty .tb .btn{margin-top:26px}.ty .pi img{width:100%;aspect-ratio:16/9;object-fit:cover}
.am{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:40px 36px;margin-top:44px}.am h3{font-size:24px;letter-spacing:-.02em;margin-bottom:12px}.am li{padding:9px 0;border-top:1px solid var(--line)}
.pn{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin-top:40px}.pn img{width:100%;aspect-ratio:4/3;object-fit:contain;background:#fff;padding:10px}
.lo{display:grid;grid-template-columns:1fr 1.600fr;gap:clamp(24px,5vw,80px);align-items:center}.lo p{margin:18px 0 24px;color:var(--soft);font-size:19px}.lo iframe{width:100%;height:clamp(300px,42vw,500px);border:0;display:block}
.fq details{border-bottom:1px solid var(--line)}.fq summary{cursor:pointer;padding:20px 40px 20px 0;font-weight:700;font-size:20px;list-style:none;position:relative}.fq summary::-webkit-details-marker{display:none}.fq summary:after{content:"+";position:absolute;right:6px;top:14px;font-size:28px;font-weight:400}.fq details[open] summary:after{content:"\2212"}.fq details p{padding:0 40px 22px 0;color:var(--soft);max-width:65ch}
.fg{display:grid;grid-template-columns:1fr 1.600fr;gap:30px clamp(24px,5vw,80px)}
.ot{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}.ot img{width:100%;aspect-ratio:4/3;object-fit:cover}.ot b{display:block;font-size:22px;margin-top:12px;letter-spacing:-.02em}.ot span{color:var(--soft)}.ot a:hover b{color:var(--acc)}
footer{padding-block:36px 48px;border-top:1px solid var(--line);color:var(--soft);font-size:16px}footer .w{display:flex;flex-wrap:wrap;gap:12px 40px;justify-content:space-between}footer a{text-decoration:underline;text-underline-offset:3px}
.fab{position:fixed;right:20px;bottom:20px;z-index:50;display:flex;gap:10px;transition:transform .35s}.fab .btn.o{display:none}
dialog{border:0;padding:0;background:none;max-width:94vw;max-height:94vh;margin:auto}dialog::backdrop{background:#0b1512ee}dialog img{max-width:94vw;max-height:86vh;background:#fff}dialog button{color:#fff;font-weight:700;min-height:44px;padding:0 6px}
/* entrada: las tres barras del logo abren la pagina */
#in{position:fixed;inset:0;z-index:99;overflow:hidden;cursor:pointer}#in i{position:absolute;top:-2%;height:104%;width:36%;background:var(--deep);transform:skewX(-31deg);animation:op .75s cubic-bezier(.75,0,.2,1) forwards}
#in i:nth-child(1){left:-70%;width:105%;animation-delay:1.350s}#in i:nth-child(2){left:34%;animation-delay:1.270s}#in i:nth-child(3){left:69%;width:110%;animation-delay:1.190s}
@keyframes op{to{transform:translateY(-106%) skewX(-31deg)}}
#in div{position:absolute;inset:0;display:grid;place-content:center;color:#fff;animation:lo 1.350s ease both}#in svg{width:clamp(190px,20vw,290px);height:auto}
@keyframes lo{0%{opacity:0;transform:scale(.94)}35%,82%{opacity:1;transform:none}100%{opacity:0}}
@media(max-width:860px){
 .top nav,.top .btn{display:none}.top .w{height:60px}.brand svg{height:27px}
 .h0 .t,.pj,.pj:nth-of-type(even),.m3 .g,.ab,.brk .w,.ct,.ph1,.ty .g,.lo,.fg{grid-template-columns:minmax(0,1fr)}
 .pj:nth-of-type(even) .ph{order:0}.h0 .t{gap:14px}.h0 .bts .btn.o{display:none}
 .cuts{height:43svh;min-height:290px}.cuts .r{inset:0 -46px;gap:5px}.cut.on{flex-grow:6}
 .tabs{grid-template-columns:1fr 1fr;column-gap:16px}.tabs a{padding:13px 0;border-top:1px solid var(--line)}.tabs a.on{border-top:3px solid var(--acc);padding-top:11px}
 .ring{max-width:320px}.bl{gap:24px 12px}.bl figure,.bl figure:nth-child(-n+2){grid-column:span 3}.bl img,.bl figure:nth-child(-n+2) img{aspect-ratio:1}.bl figcaption{font-size:16px}
 .ph1{min-height:0}.ph1 .pic{order:-1;height:42svh;min-height:280px;transform:none;margin:0}.ph1 .pic img{left:0;width:100%;transform:none}.ph1 .tx{padding:26px var(--px) 44px}
 .nu{grid-template-columns:1fr 1fr}.nu div{padding:16px 8px 16px 0}.ga{grid-template-columns:1fr}.ga figure:first-child:nth-last-child(odd) img{aspect-ratio:3/2}.ot{grid-template-columns:1fr}
 .fab{left:0;right:0;bottom:0;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:var(--bg);box-shadow:0 -1px 0 var(--line)}.fab .btn{flex:1}.fab .btn.o{display:inline-flex;flex:0 0 38%}.fab.hide{transform:translateY(110%)}
 footer{padding-bottom:110px}
}
@media(prefers-reduced-motion:reduce){*,*:after{animation:none!important;transition:none!important}html{scroll-behavior:auto}#in{display:none}}
'''
QJS=r'''
const E=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),qz=document.getElementById('qz');let n=0,A=[];
function dr(foc){const T=Q.length;let b='<div class="bar"><i style="width:'+(Math.min(n+1,T)/T*100)+'%"></i></div>';
 if(n>=T){const m=BASE+' '+Q.map((x,i)=>x.k+': '+A[i]+'.').join(' ');
  qz.innerHTML=b+'<h3 tabindex="-1">Su mensaje está listo</h3><p class="ms">'+E(m)+'</p><a class="btn" target="_blank" rel="noopener" href="https://wa.me/'+WA+'?text='+encodeURIComponent(m)+'">Enviar por WhatsApp</a><br><button class="bk">Empezar de nuevo</button>';qz.querySelector('.bk').onclick=()=>{n=0;A=[];dr(1)}}
 else{const c=Q[n];qz.innerHTML=b+'<h3 tabindex="-1">'+E(c.q)+'</h3><div class="op">'+c.o.map(o=>'<button>'+E(o)+'</button>').join('')+'</div>'+(n?'<button class="bk">Volver</button>':'');
  qz.querySelectorAll('.op button').forEach((x,i)=>x.onclick=()=>{A[n]=c.o[i];n++;dr(1)});if(n)qz.querySelector('.bk').onclick=()=>{n--;dr(1)}}
 if(foc)qz.querySelector('h3').focus({preventScroll:true})}
dr();
const fb=document.querySelector('.fab');new IntersectionObserver(e=>fb.classList.toggle('hide',e[0].isIntersecting),{threshold:.3}).observe(qz);
const dg=document.querySelector('dialog');if(dg){document.querySelectorAll('[data-z]').forEach(b=>b.onclick=()=>{const i=dg.querySelector('img');i.src=b.dataset.z;i.alt=b.querySelector('img').alt;dg.showModal()});dg.onclick=()=>dg.close()}
'''
def head(t,d,r,og): return '''<!DOCTYPE html>
<html lang="es-MX"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><meta name="description" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s"><meta name="theme-color" content="#F3F4F1">
<link rel="icon" type="image/svg+xml" href="%s../favicon.svg"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://i0.wp.com">
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@400..800&display=swap" rel="stylesheet"><style>%s</style></head><body>
'''%(h(t),h(d),h(t),h(d),h(src(og,1200)),r,CSS)
def top(r,msg):
    b=r or './'
    return '<header class="top"><div class="w"><a class="brand" href="%s" aria-label="RM Desarrollos, inicio">%s</a><nav><a href="%s#proyectos">Proyectos</a><a href="%s#modelo">Modelo 360</a><a href="%s#construidos">Construidos</a><a href="%s#brokers">Brokers</a><a href="#contacto">Contacto</a></nav><a class="btn" href="%s" target="_blank" rel="noopener">%sWhatsApp</a></div></header>'%(b,LOGO,r,r,r,r,h(wa(msg)),WAI)
def foot(r,msg,q,js=''):
    return '''<footer><div class="w"><span>RM Desarrollos. %s</span><span>Imágenes ilustrativas. Sujeto a disponibilidad.</span><a href="%s../aviso-de-privacidad/">Aviso de privacidad</a></div></footer>
<div class="fab"><a class="btn o" href="tel:%s">Llamar</a><a class="btn" href="%s" target="_blank" rel="noopener">%sWhatsApp</a></div>
<script>const WA=%s,BASE=%s,Q=%s;%s%s</script></body></html>'''%(h(ADDR),r,h(TEL),h(wa(msg)),WAI,json.dumps(WA),json.dumps(msg,ensure_ascii=False).replace('</','<\\/'),json.dumps(q,ensure_ascii=False).replace('</','<\\/'),QJS,js)
def contact(t):
    return '''<section class="sec" id="contacto"><div class="w ct"><div><h2>%s</h2><p class="lead" style="margin-top:20px">Conteste unas preguntas rápidas y se arma su mensaje de WhatsApp. También puede llamarnos o visitarnos.</p>
<dl><div><dt>Teléfono</dt><dd><a href="tel:%s">%s</a></dd></div><div><dt>Correo</dt><dd><a href="mailto:%s">%s</a></dd></div><div><dt>Oficinas</dt><dd>%s</dd></div></dl>
<p style="margin-top:22px"><a class="lk" href="https://www.google.com/maps/search/?api=1&query=%s" target="_blank" rel="noopener">Cómo llegar</a></p></div><div class="qz" id="qz"></div></div></section>'''%(h(t),h(TEL),h(TXT),h(MAIL),h(MAIL),h(ADDR),up.quote('Calle 1G 257 Campestre Mérida Yucatán'))

HP={ # texto de inicio por proyecto; si el panel agrega uno nuevo usa sus propios datos
 'mina':('76 departamentos en cuatro niveles, con locales comerciales en planta baja y alberca en la azotea.',['Departamentos de 39, 44 y 65 m²','Coworking y terraza multiusos','Carga para autos eléctricos']),
 'lula-sanctuary':('Terrenos residenciales dentro de un santuario natural, para invertir hoy y construir después.',['Casa club con albercas y gimnasio','Cancha de pádel y carril de nado','Centro holístico y temazcal'])}
def home():
    first=next((i for i,p in enumerate(P) if p['slug']=='maria-tulum'),0); o=[head('RM Desarrollos | Desarrollos en venta en Mérida y Tulum','Departamentos, terrenos y desarrollos en venta en Mérida y Tulum. 17 años de planeación, diseño y construcción. Pida información por WhatsApp.','',P[first]['foto_principal'])]
    o.append('<div id="in" aria-hidden="true"><i></i><i></i><i></i><div>%s</div></div><script>(function(){var e=document.getElementById("in"),k="rmv2";try{if(sessionStorage.getItem(k)){e.remove();return}sessionStorage.setItem(k,1)}catch(x){}e.onclick=function(){e.remove()};setTimeout(function(){e.remove()},2150)})()</script>'%LOGO)
    o.append(top('',BASE)+'<main><section class="h0"><div class="w t"><h1>Desarrollos en venta en Mérida y Tulum</h1><div><p>17 años planeando, diseñando y construyendo en la península de Yucatán.</p><div class="bts"><a class="btn" href="%s" target="_blank" rel="noopener">%sPedir información</a><a class="btn o" href="#proyectos">Ver proyectos</a></div></div></div><div class="cuts"><div class="r">'%(h(wa(BASE)),WAI))
    for i,p in enumerate(P): o.append('<a class="cut%s" href="%s/" tabindex="-1" aria-hidden="true"><div class="in">%s</div></a>'%(' on' if i==first else '',p['slug'],img(p['foto_principal'] if p['slug']!='mina' else RM+'FACHADA-FRONTAL.png','',1600,True)))
    o.append('</div></div><div class="w tabs">'+''.join('<a href="%s/"%s><b>%s</b><small>%s</small></a>'%(p['slug'],' class="on"' if i==first else '',h(p['nombre']),h(place(p))) for i,p in enumerate(P))+'</div></section>')
    o.append('<section class="sec" id="proyectos"><div class="w"><h2>Proyectos en venta</h2>')
    for p in P:
        d,f=HP.get(p['slug'],(p['subtitulo'],[]))
        o.append('<article class="pj"><a class="ph" href="%s/" tabindex="-1" aria-hidden="true">%s</a><div><p class="pl">%s</p><h3>%s</h3><p class="d">%s</p>%s<div class="bts"><a class="btn" href="%s/">Ver proyecto</a><a class="lk" href="%s" target="_blank" rel="noopener">Preguntar por WhatsApp</a></div></div></article>'%(p['slug'],img(p['foto_principal'],p['nombre'],1200),h(place(p)),h(p['nombre']),h(d),('<ul class="fx">'+''.join('<li>%s</li>'%h(x) for x in f)+'</ul>') if f else '',p['slug'],h(wa(p['mensaje_whatsapp']))))
    o.append('</div></section>')
    st=['Producción de materiales','Construcción','Equipación','Amoblamiento','Decoración','Venta','Administración hotelera']
    import math
    arcs=''
    for i in range(7):
        a=[math.radians(i*360/7+2.200),math.radians((i+1)*360/7-2.200)];q=[(100+90*math.cos(x),100+90*math.sin(x)) for x in a]
        arcs+='<path%s d="M%.2f %.2fA90 90 0 0 1 %.2f %.2f"/>'%(' class="on"' if i==0 else '',*q[0],*q[1])
    o.append('<section class="sec m3" id="modelo"><div class="w"><h2>Modelo 360</h2><p class="lead" style="margin-top:20px">Un solo equipo de principio a fin: desde producir materiales como el mármol Crema Maya hasta administrar las unidades como hotel.</p><div class="g"><div class="ring" aria-hidden="true"><svg viewBox="0 0 200 200">%s</svg><div id="rl">%s</div></div><div class="st">%s</div></div></div></section>'%(arcs,st[0],''.join('<button%s><span>%d</span>%s</button>'%(' class="on"' if i==0 else '',i+1,s) for i,s in enumerate(st))))
    o.append('<section class="sec"><div class="w ab"><div><h2>Convertimos sus sueños en inversión</h2><p class="lead">Nos enfocamos en la innovación y la calidad. En cada desarrollo buscamos la satisfacción de nuestros clientes y una inversión sólida.</p></div><div class="mv"><div><h3>Misión</h3><p>Desarrollar proyectos inmobiliarios que enriquezcan y satisfagan las necesidades de nuestros inversionistas en los lugares con más plusvalía de la península de Yucatán.</p></div><div><h3>Visión</h3><p>Ser reconocidos en el sector por nuestro compromiso con la planeación, la innovación y el diseño, adecuándonos a las necesidades del mercado y de nuestros clientes.</p></div></div></div></section>')
    C=[('Tanaj','FACHADA.jpeg'),('Kinish','20240322_115029-copia2-scaled.jpg'),('Catalina','catalina-1.jpg'),('Barlovento','barlovento.jpg'),('Departamentos Aurora','AURORA-FACHADA-01.jpg'),('Business Center','BUSINESS-CENTER_FACHADA-1.jpg')]
    o.append('<section class="sec" id="construidos" style="padding-top:0"><div class="w"><h2>Lo que ya construimos</h2><div class="bl">'+''.join('<figure>%s<figcaption>%s</figcaption></figure>'%(img(RM+f,n,900),n) for n,f in C)+'</div><div class="bch"><p>Próximamente: nuestro proyecto Beachfront</p><a class="btn o" href="%s" target="_blank" rel="noopener">Quiero enterarme primero</a></div></div></section>'%h(wa('Hola, vi la página de RM Desarrollos y quiero enterarme del proyecto Beachfront.')))
    o.append('<section class="sec brk" id="brokers"><div class="w"><h2>Venda con nosotros</h2><div><p>Si es broker o asesor inmobiliario, entre a su área para consultar la información de nuestros proyectos.</p><a class="btn" href="https://rmdesarrollos.com.mx/brokers/" target="_blank" rel="noopener">Entrar al área de brokers</a></div></div></section>')
    o.append(contact('Hablemos de su próximo proyecto')+'</main>')
    q=[dict(q='¿Qué le interesa?',k='Me interesa',o=['Departamento en Mérida','Propiedad en Tulum','Terreno en Tulum','Todavía no sé, quiero ver opciones']),dict(q='¿Para qué lo quiere?',k='Lo quiero para',o=['Vivir','Invertir','Rentar','Vivir e invertir']),dict(q='¿Cuándo quiere avanzar?',k='Quiero avanzar',o=['Ya, estoy listo','En 1 a 3 meses','Estoy comparando','Solo quiero información'])]
    js=r'''
const cs=[...document.querySelectorAll('.cut')],tb=[...document.querySelectorAll('.tabs a')],rm=matchMedia('(prefers-reduced-motion:reduce)').matches,hv=matchMedia('(hover:hover)').matches;let ci=cs.findIndex(c=>c.classList.contains('on')),au;
const go=i=>{ci=i;[cs,tb].forEach(l=>l.forEach((e,k)=>e.classList.toggle('on',k==i)))},stop=()=>clearInterval(au);
[cs,tb].forEach(l=>l.forEach((e,i)=>{if(hv)e.addEventListener('pointerenter',()=>{stop();go(i)});e.addEventListener('focus',()=>{stop();go(i)})}));
cs.forEach((e,i)=>e.addEventListener('click',v=>{if(ci!=i){v.preventDefault();stop();go(i)}}));if(!rm)au=setInterval(()=>go((ci+1)%cs.length),5200);
const sb=[...document.querySelectorAll('.st button')],rp=[...document.querySelectorAll('.ring path')],rl=document.getElementById('rl');let si=0,sa;
const sg=i=>{si=i;[sb,rp].forEach(l=>l.forEach((e,k)=>e.classList.toggle('on',k==i)));rl.textContent=sb[i].lastChild.textContent};
sb.concat(rp).forEach((e,k)=>['click','pointerenter'].forEach(t=>e.addEventListener(t,()=>{clearInterval(sa);sg(k%7)})));
if(!rm)new IntersectionObserver((e,ob)=>{if(e[0].isIntersecting){sa=setInterval(()=>sg((si+1)%7),2200);ob.disconnect()}},{threshold:.4}).observe(document.querySelector('.ring'));
'''
    o.append(foot('',BASE,q,js)); return ''.join(o)

def page(p):
    msg=p['mensaje_whatsapp']; r='../'; g=p.get('galeria') or []; ty=[x for x in g if x['pie'].startswith('Tipo ')]; ga=[x for x in g if x not in ty]
    ga+= {'lula-sanctuary':[dict(imagen=RM+'LULA_CONJUNTO_VISTA-PAJARO-01_PAGINAWEB-RM-scaled.jpg',pie='Vista aérea del conjunto')]}.get(p['slug'],[])
    o=[head(p['titulo_pagina'],p['descripcion_google'],r,p['foto_principal']),top(r,msg)]
    t=p['titulo_linea1'] if p['titulo_linea1']==p['nombre'] else p['nombre']
    o.append('<main><section class="ph1"><div class="tx"><p class="pl">%s</p><h1>%s</h1><p class="lead">%s</p><div class="bts"><a class="btn" href="%s" target="_blank" rel="noopener">%sPedir información</a></div></div><div class="pic">%s</div></section>'%(h(place(p)),h(t),h(p['subtitulo']),h(wa(msg)),WAI,img(p['foto_principal'],p['nombre'],1600,True)))
    if p.get('cifras'): o.append('<div class="w"><div class="nu">'+''.join('<div><b>%s</b><span>%s</span></div>'%(h(x['valor']),h(x['texto'])) for x in p['cifras'])+'</div></div>')
    if ga: o.append('<section class="sec"><div class="w"><h2>%s</h2><div class="ga">'%h(p.get('galeria_titulo') or 'El proyecto')+''.join('<figure><button data-z="%s" aria-label="Ampliar: %s">%s</button><figcaption>%s</figcaption></figure>'%(h(src(x['imagen'],1920)),h(x['pie']),img(x['imagen'],x['pie'],1400),h(x['pie'])) for x in ga)+'</div></div></section>')
    if ty:
        sp=[(x['pie'].split('·')+[''])[:2] for x in ty]
        o.append('<section class="sec ty"><div class="w"><h2>Elija su departamento</h2><div class="g"><div class="tb">'+''.join('<button data-i="%d"%s><span>%s</span><span>%s</span></button>'%(i,' class="on" aria-pressed="true"' if i==0 else ' aria-pressed="false"',h(a.strip()),h(b.strip())) for i,(a,b) in enumerate(sp))+'<a class="btn" id="tw" target="_blank" rel="noopener" href="%s">Preguntar por este tipo</a></div><div class="pi">'%h(wa('%s Me interesa el %s.'%(msg,ty[0]['pie'])))+''.join('<div%s>%s</div>'%('' if i==0 else ' hidden',img(x['imagen'],x['pie'],1200)) for i,x in enumerate(ty))+'</div></div></div></section>')
    o.append('<section class="sec"><div class="w"><h2>%s</h2><div class="am">'%h(p['detalle_titulo'])+''.join('<div><h3>%s</h3><ul>%s</ul></div>'%(h(x['titulo']),''.join('<li>%s</li>'%h(i) for i in x['items'])) for x in p['detalle'])+'</div>')
    if p.get('planos'): o.append('<h3 style="margin-top:72px">Planos por nivel</h3><div class="pn">'+''.join('<figure><button data-z="%s" aria-label="Ampliar plano: %s">%s</button><figcaption>%s</figcaption></figure>'%(h(src(x['imagen'],1920)),h(x['nombre']),img(x['imagen'],'Plano: '+x['nombre'],900),h(x['nombre'])) for x in p['planos'])+'</div>')
    o.append('</div></section>')
    if p.get('extra') and p['extra'].get('titulo'): o.append('<section class="sec m3"><div class="w ab"><h2>%s</h2><p class="lead">%s</p></div></section>'%(h(p['extra']['titulo']),h(p['extra']['texto'])))
    o.append('<section class="sec"><div class="w lo"><div><h2>Ubicación</h2><p>%s</p><a class="lk" href="https://www.google.com/maps/search/?api=1&query=%s" target="_blank" rel="noopener">Abrir en Google Maps</a></div><iframe title="Mapa de %s" loading="lazy" src="https://maps.google.com/maps?q=%s&z=14&output=embed"></iframe></div></section>'%(h(p['mapa_texto']),up.quote(p['mapa_busqueda']),h(p['nombre']),up.quote(p['mapa_busqueda'])))
    fq=(p.get('preguntas') or [])+S['preguntas_comunes']
    o.append('<section class="sec fq" style="padding-top:0"><div class="w fg"><h2>Preguntas frecuentes</h2><div>'+''.join('<details><summary>%s</summary><p>%s</p></details>'%(h(x['pregunta']),h(x['respuesta'].replace('las cuatro preguntas','las preguntas'))) for x in fq)+('<p style="margin-top:28px"><a class="lk" href="%s" target="_blank" rel="noopener">%s</a></p>'%(h(p['enlace']['url']),h(p['enlace']['texto'])) if p.get('enlace') else '')+'</div></div></section>')
    o.append('<div style="border-top:1px solid var(--line)"></div>'+contact('Pida información de '+p['nombre_corto']))
    o.append('<section class="sec" style="padding-top:0"><div class="w"><h2>Otros proyectos</h2><div class="ot">'+''.join('<a href="../%s/">%s<b>%s</b><span>%s</span></a>'%(q['slug'],img(q['foto_principal'],q['nombre'],900),h(q['nombre']),h(place(q))) for q in P if q is not p)+'</div></div></section></main><dialog aria-label="Imagen ampliada"><button>Cerrar</button><img alt=""></dialog>')
    q=[dict(q=x['pregunta'],k=x['prefijo'],o=x['opciones']) for x in p['cotizador'] if 'presupuesto' not in x['pregunta'].lower()]
    js='' if not ty else 'const TY=%s,tbs=[...document.querySelectorAll(".tb button")],pis=[...document.querySelectorAll(".pi>div")];tbs.forEach((b,i)=>b.onclick=()=>{tbs.forEach((x,k)=>{x.classList.toggle("on",k==i);x.setAttribute("aria-pressed",k==i);pis[k].hidden=k!=i});document.getElementById("tw").href="https://wa.me/"+WA+"?text="+encodeURIComponent(BASE+" Me interesa el "+TY[i]+".")});'%json.dumps([x['pie'] for x in ty],ensure_ascii=False)
    o.append(foot(r,msg,q,js)); return ''.join(o)

os.makedirs(OUT,exist_ok=True)
open(os.path.join(OUT,'index.html'),'w',encoding='utf-8').write(home())
for p in P:
    os.makedirs(os.path.join(OUT,p['slug']),exist_ok=True); open(os.path.join(OUT,p['slug'],'index.html'),'w',encoding='utf-8').write(page(p))
print('ok v2',len(P)+1)
