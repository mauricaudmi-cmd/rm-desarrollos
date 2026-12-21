#!/usr/bin/env python3
# Genera una landing por proyecto de RM Desarrollos en /home/claude/climas/rm-desarrollos/<slug>/index.html
import os, json, html

LOGO = 'https://rmdesarrollos.com.mx/wp-content/uploads/2024/09/rmlogoblancocuadrado.png'
W = 'https://static.wixstatic.com/media/c27c41_'
L = 'https://lulasanctuary.com/_next/image?url=%2Fimages%2F'
RM = 'https://rmdesarrollos.com.mx/wp-content/uploads/2024/09/'

import os as _os
_HERE=_os.path.dirname(_os.path.abspath(__file__))
OUT=_os.path.dirname(_HERE)
_S=json.load(open(_os.path.join(OUT,'datos','sitio.json'),encoding='utf-8'))
WA=_S['whatsapp'];PHONE_TEL=_S['telefono_tel'];PHONE_TXT=_S['telefono_texto'];ADDR=_S['direccion'];EMAIL=_S['correo']
FAQ_COMUN=[(x['pregunta'],x['respuesta']) for x in _S['preguntas_comunes']]
FAQ={}
P=[]
_d=_os.path.join(OUT,'datos','proyectos')
_js=[json.load(open(_os.path.join(_d,f),encoding='utf-8')) for f in _os.listdir(_d) if f.endswith('.json')]
for j in sorted(_js,key=lambda j:j.get('orden',99)):
    FAQ[j['slug']]=[(x['pregunta'],x['respuesta']) for x in (j.get('preguntas') or [])]
    P.append(dict(slug=j['slug'],name=j['nombre'],short=j['nombre_corto'],title=j['titulo_pagina'],desc=j['descripcion_google'],
      h1=[j['titulo_linea1'],j['titulo_linea2']],sub=j['subtitulo'],hero=j['foto_principal'],chips=j['etiquetas'],cta=j['texto_boton'],msg=j['mensaje_whatsapp'],
      facts=[(x['valor'],x['texto']) for x in (j.get('cifras') or [])] or None,
      gal_kick=(j.get('galeria_kick') or ''),gal_title=j.get('galeria_titulo') or None,gal=[(x['imagen'],x['pie']) for x in (j.get('galeria') or [])],
      det_kick=j['detalle_kick'],det_title=j['detalle_titulo'],det=[(x['titulo'],x['items']) for x in j['detalle']],
      plans=[(x['imagen'],x['nombre']) for x in (j.get('planos') or [])],
      extra=((j['extra'].get('titulo',''),j['extra'].get('texto','')) if j.get('extra') else None),
      map_q=j['mapa_busqueda'],map_lbl=j['mapa_texto'],
      link=((j['enlace']['texto'],j['enlace']['url']) if j.get('enlace') else None),
      quiz=[(x['pregunta'],x['prefijo'],x['opciones']) for x in j['cotizador']],
      rec=(j.get('recorrido') or []),rec_foto=j.get('recorrido_foto') or '',rec_titulo=j.get('recorrido_titulo') or 'Recorrido',rec_kick=j.get('recorrido_kick') or 'Recorrido'))

ICON = 'https://rmdesarrollos.com.mx/wp-content/uploads/2024/09/rmlogoblancocuadrado.png'

CSS = r"""
:root{--selva:#0D1916;--selva2:#14251F;--piedra:#E8E7E1;--marmol:#D6CBB2;--cenote:#38C2BA;--tinta:#0D1916;--w:'Archivo',system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:var(--w);background:var(--selva);color:var(--piedra);font-size:17px;line-height:1.55;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
.cond{font-stretch:62%;font-weight:800;text-transform:uppercase;letter-spacing:-.01em;line-height:.88}
.wrap{max-width:1180px;margin:0 auto;padding:0 clamp(18px,4vw,48px)}
.top{position:fixed;inset:0 0 auto 0;z-index:50;display:flex;align-items:center;justify-content:space-between;padding:12px clamp(18px,4vw,48px);background:linear-gradient(#0D1916ee,#0D191600)}
.brand{display:flex;align-items:center;gap:10px}
.brand img{height:38px;width:auto}
.brand b{font-stretch:62%;font-weight:800;font-size:20px;letter-spacing:.02em;text-transform:uppercase;line-height:1}
.top .r{display:flex;align-items:center;gap:18px;font-size:15px}
.top .r a.back{opacity:.8}.top .r a.back:hover{opacity:1;color:var(--cenote)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;background:var(--cenote);color:var(--tinta);font-weight:700;font-size:17px;padding:15px 24px;border-radius:2px;border:0;cursor:pointer;font-family:var(--w);text-align:center}
.btn:hover{background:#5fd6cf}
.btn.sm{padding:10px 16px;font-size:15px}
.btn svg{width:22px;height:22px;flex:none}
.pulse{animation:pulse 2.4s ease-out infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 #38C2BA88}70%,100%{box-shadow:0 0 0 16px #38C2BA00}}
.hero{position:relative;min-height:100svh;display:flex;flex-direction:column;justify-content:flex-end;overflow:hidden}
.hero .bg{position:absolute;inset:0;background-size:cover;background-position:center;transform:scale(1.08);animation:zoom 16s ease-out forwards}
@keyframes zoom{to{transform:scale(1)}}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0D1916b0 0%,#0D191660 38%,#0D1916dd 76%,#0D1916 100%)}
.hero .in{position:relative;z-index:2;padding:90px 0 34px}
.hero h1{font-size:clamp(60px,min(15vw,24vh),210px);overflow:hidden;padding-top:6px}
.hero h1 span{display:block;text-shadow:0 2px 28px #0D1916aa;transform:translateY(105%);animation:up .9s cubic-bezier(.2,.8,.2,1) forwards}
.hero h1 span:nth-child(2){animation-delay:.12s;color:var(--marmol)}
@keyframes up{to{transform:none}}
.hero p.sub{font-size:clamp(17px,1.5vw,21px);max-width:620px;color:#e8e7e1ee;margin:20px 0 22px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:24px}
.chips span{border:1px solid #ffffff55;padding:7px 13px;font-size:15px;font-weight:600;background:#0D191677}
.hero .cta{display:flex;gap:12px;flex-wrap:wrap}
.facts{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid #ffffff22;border-bottom:1px solid #ffffff22}
.facts div{padding:22px clamp(12px,2vw,26px);border-right:1px solid #ffffff22}
.facts div:last-child{border-right:0}.facts div:first-child{padding-left:0}
.facts b{display:block;font-stretch:62%;font-weight:800;font-size:clamp(40px,6vw,70px);line-height:.9;color:var(--marmol)}
.facts small{display:block;margin-top:6px;font-size:15px;color:#e8e7e1cc}
section{padding:clamp(60px,9vw,120px) 0}
.kick{font-size:15px;font-weight:600;color:var(--cenote);margin-bottom:14px}
h2.cond{font-size:clamp(42px,7vw,100px)}
.gal{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-left:max(clamp(18px,4vw,48px),calc((100vw - 1180px)/2 + clamp(18px,4vw,48px)));padding:34px max(clamp(18px,4vw,48px),calc((100vw - 1180px)/2 + clamp(18px,4vw,48px))) 14px;margin-top:10px;-webkit-overflow-scrolling:touch;scrollbar-width:thin;scrollbar-color:#38C2BA #14251F}
.gal::-webkit-scrollbar{height:6px}.gal::-webkit-scrollbar-track{background:#14251F}.gal::-webkit-scrollbar-thumb{background:#38C2BA}
.gal figure{flex:0 0 min(78vw,520px);scroll-snap-align:start}
.gal img{width:100%;aspect-ratio:16/10;object-fit:cover;background:#14251F}
.gal figcaption{font-size:15px;color:#e8e7e1cc;margin-top:8px;font-weight:500}
.det{background:var(--piedra);color:var(--tinta)}
.det .kick{color:#13706b}
.dg{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:34px;margin-top:40px}
.dg div{border-top:2px solid var(--tinta);padding-top:14px}
.dg h3{font-stretch:62%;text-transform:uppercase;font-weight:800;font-size:28px;line-height:1;margin-bottom:12px}
.dg li{list-style:none;padding:7px 0;border-bottom:1px solid #0D191622;font-size:17px}
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin-top:46px}
.plans figure img{width:100%;aspect-ratio:16/9;object-fit:cover}
.plans figcaption{font-size:15px;margin-top:8px;font-weight:600}
.extra{background:var(--selva2)}
.extra p{font-size:clamp(20px,2.2vw,28px);line-height:1.35;max-width:820px;margin-top:20px;color:#e8e7e1}
.loc{display:grid;grid-template-columns:1fr 1.3fr;gap:clamp(24px,5vw,70px);align-items:center}
.loc iframe{width:100%;height:340px;border:0;filter:grayscale(.4) contrast(1.05)}
.loc p{margin:16px 0 22px;font-size:20px;color:#e8e7e1}
.quizs{background:var(--selva2)}
#quiz{max-width:640px;margin-top:30px}
.qbar{height:4px;background:#ffffff22;margin-bottom:22px}.qbar i{display:block;height:100%;background:var(--cenote);transition:width .4s}
.qstep{animation:qin .35s ease both}
@keyframes qin{from{opacity:0;transform:translateX(18px)}to{opacity:1;transform:none}}
.qstep h3{font-size:clamp(24px,3vw,32px);line-height:1.15;margin-bottom:18px;font-weight:700}
.opts{display:grid;gap:10px}
.opts button{background:transparent;border:1px solid #ffffff44;color:var(--piedra);font:600 18px var(--w);padding:16px 18px;text-align:left;cursor:pointer;border-radius:2px}
.opts button:hover{border-color:var(--cenote);background:#38C2BA18}
.back{background:none;border:0;color:#e8e7e1aa;font:500 15px var(--w);margin-top:16px;cursor:pointer;text-decoration:underline}
.msg{border-left:3px solid var(--cenote);padding:12px 16px;margin:0 0 22px;background:#ffffff0d;font-size:17px}
:focus-visible{outline:3px solid var(--cenote);outline-offset:3px}
.btn.call{background:transparent;color:var(--piedra);border:1px solid #ffffff77}.btn.call:hover{border-color:var(--cenote);color:var(--cenote);background:transparent}
.faq{background:var(--piedra);color:var(--tinta)}.faq .kick{color:#13706b}
.faq details{border-top:2px solid var(--tinta);padding:18px 0}.faq details:last-child{border-bottom:2px solid var(--tinta)}
.faq summary{cursor:pointer;font-weight:700;font-size:clamp(19px,2.2vw,24px);list-style:none;display:flex;justify-content:space-between;gap:20px}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:'+';font-size:28px;line-height:1;flex:none}
.faq details[open] summary:after{content:'–'}
.faq details p{margin-top:12px;font-size:18px;max-width:760px}
.more{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:34px}
.more a{position:relative;display:block;aspect-ratio:4/3;overflow:hidden;background:var(--selva2)}
.more img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.more a:hover img{transform:scale(1.05)}
.more a:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0D191600 40%,#0D1916ee)}
.more span{position:absolute;left:16px;bottom:14px;z-index:2;font-stretch:62%;font-weight:800;text-transform:uppercase;font-size:30px;line-height:1}
.more small{display:block;font:500 14px var(--w);color:var(--cenote);margin-bottom:4px;text-transform:none}
.share{background:none;border:0;color:var(--marmol);text-decoration:underline;font:500 16px var(--w);cursor:pointer;padding:0}
footer a{text-decoration:underline}
footer{padding:34px 0 110px;font-size:14px;color:#e8e7e1aa;border-top:1px solid #ffffff22}
footer .wrap{display:flex;flex-wrap:wrap;gap:12px 30px;justify-content:space-between}
.fab{position:fixed;right:16px;bottom:16px;z-index:60;display:flex;align-items:center;gap:10px;background:#25D366;color:#0b2a17;font-weight:700;padding:14px 20px;border-radius:999px;box-shadow:0 8px 26px #0008;animation:pulse2 2.4s ease-out infinite}
.fab{transition:opacity .3s,transform .3s}.fab.hide{opacity:0;pointer-events:none;transform:translateY(20px)}
.fab svg{width:24px;height:24px}
@keyframes pulse2{0%{box-shadow:0 8px 26px #0008,0 0 0 0 #25D36688}70%,100%{box-shadow:0 8px 26px #0008,0 0 0 16px #25D36600}}
@media(max-width:760px){.hero:after{background:linear-gradient(180deg,#0D191655 0%,#0D191600 28%,#0D191600 38%,#0D191699 58%,#0D1916e8 84%,#0D1916 100%)}.chips span{background:#0D1916aa}.hero h1 span{text-shadow:0 2px 20px #0D1916cc}.hero p.sub{text-shadow:0 1px 12px #0D1916}.top .r a.back{display:none}.facts{grid-template-columns:repeat(2,1fr)}.facts div:nth-child(2){border-right:0}.facts div:nth-child(odd){padding-left:0}.facts div:nth-child(even){padding-left:18px}.facts div:nth-child(-n+2){border-bottom:1px solid #ffffff22}.loc{grid-template-columns:1fr}.hero .cta .btn{width:100%}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.hero h1 span{transform:none}.hero .bg{transform:none}}
.rec{position:relative;height:calc(100svh + var(--n)*80vh)}
.rec-stage{position:sticky;top:0;height:100svh;overflow:hidden;background:#06100d;perspective:1400px}
.rec-tilt{position:absolute;inset:0;transform-style:preserve-3d;will-change:transform}
.rec-img{position:absolute;left:0;top:0;width:4032px;height:3024px;max-width:none;transform-origin:0 0;will-change:transform}
.rec-shade{position:absolute;inset:0;background:linear-gradient(180deg,#0D191688 0%,#0D191600 28%,#0D191600 55%,#0D1916ee 100%);pointer-events:none}
.rec-head{position:absolute;left:0;right:0;top:86px;z-index:3}
.rec-head h2{font-size:clamp(34px,5vw,64px);text-shadow:0 3px 24px #000a}
.rec-cap{position:absolute;left:0;right:0;bottom:70px;z-index:3;pointer-events:none}
.rec-cap .c{position:absolute;left:0;bottom:0;max-width:520px;opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s}
.rec-cap .c.on{opacity:1;transform:none}
.rec-cap h3{font-size:clamp(26px,3.6vw,44px);font-stretch:62%;font-weight:800;text-transform:uppercase;line-height:.95;text-shadow:0 3px 20px #000c}
.rec-cap p{margin-top:8px;font-size:18px;text-shadow:0 2px 14px #000d}
.rec-dots{position:absolute;right:clamp(16px,3vw,40px);top:50%;transform:translateY(-50%);z-index:3;display:flex;flex-direction:column;gap:10px}
.rec-dots i{width:9px;height:9px;border-radius:50%;background:#ffffff55;transition:all .3s}
.rec-dots i.on{background:var(--cenote);transform:scale(1.5)}
.rec-hint{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);z-index:3;font-size:14px;color:#ffffffcc;animation:hint 2s ease-in-out infinite;transition:opacity .4s}
@keyframes hint{50%{transform:translate(-50%,6px)}}
@media(max-width:700px){.rec-cap{bottom:60px}.rec-head{top:76px}}
@media(prefers-reduced-motion:reduce){.rec{height:auto}.rec-stage{position:relative;height:auto;perspective:none}.rec-tilt,.rec-shade,.rec-dots,.rec-hint{display:none}.rec-head{position:relative;top:0;padding:30px 0 10px}.rec-cap{position:relative;bottom:0;padding-bottom:30px}.rec-cap .c{position:relative;opacity:1;transform:none;margin-bottom:18px}}
"""

WA_SVG = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.2c-.2.6-1.300 1.200-1.800 1.200-.5.100-1 .2-3.300-.7-2.800-1.100-4.600-4-4.700-4.200-.1-.2-1.100-1.500-1.100-2.800s.7-2 1-2.300c.2-.3.500-.3.700-.3h.5c.2 0 .4 0 .6.500l.9 2.100c.1.200.1.400 0 .5l-.4.600c-.2.200-.3.400-.1.700.2.300.8 1.300 1.700 2.100 1.100 1 2 1.300 2.300 1.400.3.100.5.100.6-.1l.9-1.100c.2-.2.400-.2.600-.1l2 1c.3.100.5.200.5.400.1.100.1.600-.1 1.200z"/></svg>'


def h(s):
    return html.escape(s, quote=True)


def build(p):
    wa = lambda m: 'https://wa.me/%s?text=%s' % (WA, __import__('urllib.parse').parse.quote(m))
    o = []
    o.append('<!DOCTYPE html><html lang="es-MX"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">')
    o.append('<title>%s</title><meta name="description" content="%s">' % (h(p['title']), h(p['desc'])))
    o.append('<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s">' % (h(p['title']), h(p['desc']), h(p['hero'])))
    o.append('<link rel="icon" href="%s"><link rel="apple-touch-icon" href="%s"><meta name="theme-color" content="#0D1916"><link rel="preload" as="image" href="%s" fetchpriority="high">' % (ICON, ICON, h(p['hero'])))
    ld = {"@context":"https://schema.org","@type":"RealEstateAgent","name":"RM Desarrollos","url":"https://rmdesarrollos.com.mx/","telephone":PHONE_TEL,"email":"ventas@rmdesarrollos.com.mx","image":ICON,"address":{"@type":"PostalAddress","streetAddress":"Calle 1G #257 x 36 y 38, Colonia Campestre","postalCode":"97120","addressLocality":"Mérida","addressRegion":"Yucatán","addressCountry":"MX"}}
    o.append('<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))
    o.append('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>')
    o.append('<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..900&display=swap" rel="stylesheet">')
    o.append('<style>%s</style></head><body>' % CSS)
    # barra
    o.append('<header class="top"><a class="brand" href="../"><img src="%s" alt="RM Desarrollos"><b>RM Desarrollos</b></a><div class="r"><a class="back" href="../#proyectos">Todos los proyectos</a><a class="btn sm" href="%s" target="_blank" rel="noopener">WhatsApp</a></div></header>' % (LOGO, wa(p['msg'])))
    # hero
    o.append('<main><div class="hero"><div class="bg" style="background-image:url(\'%s\')"></div><div class="wrap in">' % p['hero'])
    o.append('<h1 class="cond"><span>%s</span><span>%s</span></h1>' % (h(p['h1'][0]), h(p['h1'][1])))
    o.append('<p class="sub">%s</p><div class="chips">%s</div>' % (h(p['sub']), ''.join('<span>%s</span>' % h(c) for c in p['chips'])))
    o.append('<div class="cta"><a class="btn pulse" href="%s" target="_blank" rel="noopener">%s %s</a><a class="btn call" href="tel:%s">Llamar al %s</a></div></div></div>' % (wa(p['msg']), WA_SVG, h(p['cta']), PHONE_TEL, PHONE_TXT))
    if p.get('facts'):
        o.append('<div class="wrap"><div class="facts">%s</div></div>' % ''.join('<div><b>%s</b><small>%s</small></div>' % (h(a), h(b)) for a, b in p['facts']))
    if p.get('rec') and p.get('rec_foto'):
        n = len(p['rec'])
        o.append('<section class="rec" style="--n:%d" id="recorrido"><div class="rec-stage"><div class="rec-tilt" id="rt"><img class="rec-img" id="ri" src="%s" alt="%s" width="4032" height="3024" decoding="async"></div><div class="rec-shade"></div>' % (n, h(p['rec_foto']), h(p['name'])))
        o.append('<div class="wrap rec-head"><div class="kick">%s</div><h2 class="cond">%s</h2></div>' % (h(p['rec_kick']), h(p['rec_titulo'])))
        o.append('<div class="wrap rec-cap">%s</div>' % ''.join('<div class="c"><h3>%s</h3><p>%s</p></div>' % (h(k.get('titulo','')), h(k.get('texto',''))) for k in p['rec']))
        o.append('<div class="rec-dots">%s</div><div class="rec-hint" id="rh">Siga bajando</div></div></section>' % ('<i></i>' * n))
        o.append('<script>const REC=%s;' % json.dumps([[float(k.get('x',.5)), float(k.get('y',.5)), float(k.get('zoom',1))] for k in p['rec']]))
        o.append(r"""
(function(){const sec=document.getElementById('recorrido'),st=sec.querySelector('.rec-stage'),im=document.getElementById('ri'),tl=document.getElementById('rt'),caps=[...sec.querySelectorAll('.c')],dots=[...sec.querySelectorAll('.rec-dots i')],hint=document.getElementById('rh');
const IW=4032,IH=3024;let sw,sh,base,K=[];
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
function lay(){sw=st.clientWidth;sh=st.clientHeight;base=Math.max(sw/IW,sh/IH);K=REC.map(([x,y,z])=>{const s=base*z;let tx=sw/2-x*IW*s,ty=sh/2-y*IH*s;tx=Math.min(0,Math.max(sw-IW*s,tx));ty=Math.min(0,Math.max(sh-IH*s,ty));return[tx,ty,s]})}
function upd(){const r=sec.getBoundingClientRect(),tot=sec.offsetHeight-st.offsetHeight,p=Math.min(1,Math.max(0,-r.top/tot)),n=K.length;if(n<2)return;const f=p*(n-1),i=Math.min(n-2,Math.floor(f)),u=ease(f-i),a=K[i],b=K[i+1];
const tx=a[0]+(b[0]-a[0])*u,ty=a[1]+(b[1]-a[1])*u,s=a[2]+(b[2]-a[2])*u;im.style.transform='translate3d('+tx+'px,'+ty+'px,0) scale('+s+')';
const dir=(b[0]-a[0])>=0?1:-1,w=Math.sin(u*Math.PI);tl.style.transform='rotateY('+(dir*w*5)+'deg) rotateX('+(w*2.5)+'deg)';
const act=Math.round(f);caps.forEach((c,k)=>c.classList.toggle('on',k===act));dots.forEach((d,k)=>d.classList.toggle('on',k===act));hint.style.opacity=p>.03?0:1}
lay();upd();addEventListener('resize',()=>{lay();upd()});addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});
})();
</script>""")
    # galeria
    if p['gal']:
        o.append('<section style="padding-bottom:20px"><div class="wrap"><div class="kick">%s</div><h2 class="cond">%s</h2></div>' % (h(p['gal_kick']), h(p['gal_title'])))
        o.append('<div class="gal">%s</div><div class="wrap"><p style="font-size:14px;color:#e8e7e1aa;margin-top:6px">Imágenes ilustrativas. Sujeto a disponibilidad.</p></div></section>' % ''.join('<figure><img src="%s" alt="%s" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>' % (h(u), h(c), h(c)) for u, c in p['gal']))
    # detalles
    o.append('<section class="det"><div class="wrap"><div class="kick">%s</div><h2 class="cond">%s</h2><div class="dg">' % (h(p['det_kick']), h(p['det_title'])))
    for t, items in p['det']:
        o.append('<div><h3>%s</h3><ul>%s</ul></div>' % (h(t), ''.join('<li>%s</li>' % h(i) for i in items)))
    o.append('</div>')
    if p['plans']:
        o.append('<div class="plans">%s</div>' % ''.join('<figure><img src="%s" alt="Plano: %s" loading="lazy"><figcaption>Plano · %s</figcaption></figure>' % (h(u), h(c), h(c)) for u, c in p['plans']))
    o.append('</div></section>')
    if p.get('extra'):
        o.append('<section class="extra"><div class="wrap"><div class="kick">Nuestro compromiso</div><h2 class="cond">%s</h2><p>%s</p></div></section>' % (h(p['extra'][0]), h(p['extra'][1])))
    # ubicacion
    import urllib.parse as up
    o.append('<section><div class="wrap loc"><div><div class="kick">Ubicación</div><h2 class="cond" style="font-size:clamp(38px,5vw,70px)">Dónde<br>estamos</h2><p>%s</p>' % h(p['map_lbl']))
    o.append('<a class="btn line" style="background:transparent;color:var(--piedra);border:1px solid #ffffff55" href="https://www.google.com/maps/search/?api=1&query=%s" target="_blank" rel="noopener">Abrir en Google Maps</a></div>' % up.quote(p['map_q']))
    o.append('<iframe title="Mapa de %s" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=%s&z=14&output=embed"></iframe></div></section>' % (h(p['name']), up.quote(p['map_q'])))
    # faq
    faq = FAQ.get(p['slug'], []) + FAQ_COMUN
    o.append('<section class="faq"><div class="wrap"><div class="kick">Dudas frecuentes</div><h2 class="cond" style="font-size:clamp(38px,5.5vw,76px);margin-bottom:34px">Preguntas<br>y respuestas</h2>')
    o.append(''.join('<details><summary>%s</summary><p>%s</p></details>' % (h(q), h(a)) for q, a in faq))
    o.append('</div></section>')
    # quiz
    o.append('<section class="quizs"><div class="wrap"><div class="kick">Cuatro preguntas</div><h2 class="cond" style="font-size:clamp(38px,5.5vw,76px)">Le armamos<br>su mensaje</h2><div id="quiz"></div>')
    if p['link']:
        o.append('<p style="margin-top:34px"><a href="%s" target="_blank" rel="noopener" style="text-decoration:underline;color:var(--marmol)">%s</a></p>' % (h(p['link'][1]), h(p['link'][0])))
    o.append('</div></section>')
    o.append('<section><div class="wrap"><div class="kick">También de RM Desarrollos</div><h2 class="cond" style="font-size:clamp(38px,5.5vw,76px)">Otros proyectos</h2><div class="more">')
    for q in P:
        if q['slug'] != p['slug']:
            o.append('<a href="../%s/"><img src="%s" alt="%s" loading="lazy" decoding="async"><span><small>%s</small>%s</span></a>' % (q['slug'], h(q['hero']), h(q['name']), h(q['sub'].split('.')[0][:60]) if False else '', h(q['name'])))
    o.append('</div></div></section></main>')
    o.append('<footer><div class="wrap"><span>© RM Desarrollos · Calle 1G #257 x 36 y 38, Col. Campestre, Mérida, Yucatán</span><span><a href="mailto:ventas@rmdesarrollos.com.mx">ventas@rmdesarrollos.com.mx</a> · <a href="tel:%s">%s</a></span><span>Imágenes ilustrativas. Sujeto a disponibilidad. · <a href="../aviso-de-privacidad/">Aviso de privacidad</a> · <button class="share" id="sh">Compartir por WhatsApp</button></span></div></footer>' % (PHONE_TEL, PHONE_TXT))
    o.append('<a class="fab" href="%s" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">%s<span>WhatsApp</span></a>' % (wa(p['msg']), WA_SVG))
    q = [dict(q=a, k=b, o=c) for a, b, c in p['quiz']]
    o.append('<script>const WA=%s,BASE=%s,Q=%s;' % (json.dumps(WA), json.dumps(p['msg']), json.dumps(q, ensure_ascii=False)))
    o.append(r"""
const quiz=document.getElementById('quiz');let step=0,ans=[];
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function draw(){
  if(step>=Q.length){
    const msg=BASE+' '+Q.map((x,i)=>x.k+': '+ans[i]+'.').join(' ');
    quiz.innerHTML='<div class="qbar"><i style="width:100%"></i></div><div class="qstep"><h3>Listo. Así queda su mensaje</h3><div class="msg">'+esc(msg)+'</div><a class="btn" target="_blank" rel="noopener" href="https://wa.me/'+WA+'?text='+encodeURIComponent(msg)+'">Enviar por WhatsApp</a><br><button class="back" id="rs">Empezar de nuevo</button></div>';
    document.getElementById('rs').onclick=()=>{step=0;ans=[];draw()};return;
  }
  const c=Q[step];
  quiz.innerHTML='<div class="qbar"><i style="width:'+((step+1)/Q.length*100)+'%"></i></div><div class="qstep"><h3>'+esc(c.q)+'</h3><div class="opts">'+c.o.map(o=>'<button>'+esc(o)+'</button>').join('')+'</div>'+(step?'<button class="back" id="bk">Volver</button>':'')+'</div>';
  quiz.querySelectorAll('.opts button').forEach(b=>b.onclick=()=>{ans[step]=b.textContent;step++;draw()});
  const bk=document.getElementById('bk');if(bk)bk.onclick=()=>{step--;draw()};
}
draw();
document.getElementById('sh').onclick=()=>window.open('https://wa.me/?text='+encodeURIComponent('Mire este proyecto de RM Desarrollos: '+location.href.split('?')[0]),'_blank');\nconst fab=document.querySelector('.fab'),cta=document.querySelector('.hero .cta');
if('IntersectionObserver' in window){new IntersectionObserver(e=>fab.classList.toggle('hide',e[0].isIntersecting),{threshold:.2}).observe(cta)}
</script></body></html>""")
    return ''.join(o)


for p in P:
    d = os.path.join(OUT, p['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(build(p))
    print('ok', p['slug'])
