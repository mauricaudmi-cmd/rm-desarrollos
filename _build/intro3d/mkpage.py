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
s=re.sub(r'https://(rmdesarrollos\.com\.mx/wp-content/uploads/2024/09/)AEREA-2\.png',r'https://i0.wp.com/\1AEREA-2-2048x1536.png?w=2000&quality=82',s)
for x in ['logo.svg','favicon.svg','mina/','parque-tixpehual/','maria-tulum/','lula-sanctuary/','aviso-de-privacidad/']:
    s=s.replace('href="%s"'%x,'href="../%s"'%x).replace('src="%s"'%x,'src="../%s"'%x)
open(O+'index.html','w',encoding='utf-8').write(s);shutil.copy('intro3d.js?v=2',O)
