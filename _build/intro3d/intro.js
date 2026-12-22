import {Scene,PerspectiveCamera,WebGLRenderer,Group,Mesh,LineSegments,Points,ExtrudeGeometry,SphereGeometry,BoxGeometry,PlaneGeometry,BufferGeometry,Float32BufferAttribute,MeshStandardMaterial,MeshBasicMaterial,LineBasicMaterial,PointsMaterial,ShaderMaterial,CanvasTexture,RepeatWrapping,SRGBColorSpace,ACESFilmicToneMapping,PMREMGenerator,PointLight,DirectionalLight,Plane,Vector2,Vector3,Color,FogExp2,AdditiveBlending,HalfFloatType,WebGLRenderTarget} from 'three';
import {SVGLoader} from 'three/examples/jsm/loaders/SVGLoader.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';

const RISE=2.0,HOLD=2.5,END=3.3,BG=0x030605;
const cl=x=>Math.min(1,Math.max(0,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
const outExpo=x=>x>=1?1:1-Math.pow(2,-9*x),inOut=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,inCub=x=>x*x*x;
let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;

function wire(sh){const p=sh.getPoints(14),v=[],n=p.length,Z=-16;for(let i=0;i<n;i++){const a=p[i],b=p[(i+1)%n],c=p[(i+n-1)%n];if(a.distanceTo(b)<.01)continue;
  for(const z of [.02,Z])v.push(a.x/10,a.y/10,z,b.x/10,b.y/10,z);const u=Math.atan2(a.y-c.y,a.x-c.x),w=Math.atan2(b.y-a.y,b.x-a.x);if(Math.abs(Math.sin((w-u)/2))>.3)v.push(a.x/10,a.y/10,.02,a.x/10,a.y/10,Z)}
  const g=new BufferGeometry();g.setAttribute('position',new Float32BufferAttribute(v,3));return g}
export function create(canvas,svg){
  const R=new WebGLRenderer({canvas,antialias:false,powerPreference:'high-performance'});
  R.toneMapping=ACESFilmicToneMapping;R.toneMappingExposure=1.1;R.localClippingEnabled=true;R.setClearColor(BG,1);
  const S=new Scene();S.background=new Color(BG);S.fog=new FogExp2(BG,.021);
  const cam=new PerspectiveCamera(38,1,.05,300);
  // reflejos: cuarto oscuro con tiras de luz
  const E=new Scene(),lb=(c,i,x,y,z,w,h,d)=>{const m=new Mesh(new BoxGeometry(w,h,d),new MeshBasicMaterial({color:new Color(c).multiplyScalar(i)}));m.position.set(x,y,z);E.add(m)};
  lb('#ffe2b0',5,-14,8,4,1,14,8);lb('#7ff0e6',7,15,5,-3,1,16,5);lb('#ffffff',7,0,16,2,18,1,5);lb('#ffd9a0',4,3,3,18,10,2,1);E.background=new Color('#0a1512');
  const pm=new PMREMGenerator(R);S.environment=pm.fromScene(E,.03).texture;

  // ventanas
  const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,256,256);
  for(let i=0;i<16;i++)for(let j=0;j<16;j++){const r=rnd();if(r<.5){x.fillStyle=r<.07?'#8ff5ec':['#ffc977','#ffdca6','#e79c48','#5a3f20'][Math.floor(rnd()*4)];x.fillRect(i*16+3,j*16+4,10,8)}}
  const tx=new CanvasTexture(c);tx.wrapS=tx.wrapT=RepeatWrapping;tx.repeat.set(1/42,1/42);tx.colorSpace=SRGBColorSpace;tx.anisotropy=8;

  const up=new Plane(new Vector3(0,1,0),0),dn=new Plane(new Vector3(0,-1,0),0);
  const mats=(cp,k)=>({face:new MeshStandardMaterial({color:'#efe9da',metalness:.55,roughness:.24,emissive:'#efe9da',emissiveIntensity:0,envMapIntensity:k,clippingPlanes:[cp]}),
    side:new MeshStandardMaterial({color:'#1b2f29',metalness:.85,roughness:.28,emissive:'#ffffff',emissiveMap:tx,emissiveIntensity:1.500*k,envMapIntensity:k,clippingPlanes:[cp]}),
    edge:new LineBasicMaterial({color:new Color('#38C2BA').multiplyScalar(2.600*k),transparent:true,clippingPlanes:[cp]})});
  const A=mats(up,1),B=mats(dn,.8);
  const inner=svg.replace(/^[\s\S]*?<g[^>]*>/,'').replace(/<\/g>[\s\S]*$/,'');
  const data=new SVGLoader().parse('<svg xmlns="http://www.w3.org/2000/svg"><g fill="#fff" transform="translate(-105.5,77.8) scale(1,-1)">'+inner.replace(/<circle[^>]*>/,'')+'</g></svg>');
  const main=new Group(),refl=new Group();refl.scale.y=-1;S.add(main,refl);const parts=[];
  data.paths.forEach(p=>p.toShapes(true).forEach(sh=>{
    const g=new ExtrudeGeometry(sh,{depth:160,bevelEnabled:true,bevelThickness:1.500,bevelSize:.55,bevelOffset:-.55,bevelSegments:2,curveSegments:14});
    g.translate(0,0,-161.500);g.scale(.1,.1,.1);const e=wire(sh);
    const mk=(M,G)=>{const o=new Group();o.add(new Mesh(g,[M.face,M.side]),new LineSegments(e,M.edge));G.add(o);return o};
    parts.push([mk(A,main),mk(B,refl)])}));
  const sg=new SphereGeometry(1.088,48,32),dot=new Mesh(sg,A.face),dot2=new Mesh(sg,B.face);main.add(dot);refl.add(dot2);

  // suelo pulido y cuadricula de plano
  const floor=new Mesh(new PlaneGeometry(400,400),new MeshBasicMaterial({color:BG,transparent:true,opacity:.8}));floor.rotation.x=-Math.PI/2;S.add(floor);
  const grid=new Mesh(new PlaneGeometry(160,160),new ShaderMaterial({transparent:true,depthWrite:false,blending:AdditiveBlending,uniforms:{r:{value:0},o:{value:1}},
    vertexShader:'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:'varying vec2 p;uniform float r,o;float l(vec2 q,float w){vec2 g=abs(fract(q-.5)-.5)/fwidth(q);return 1.-min(min(g.x,g.y)/w,1.);}void main(){float d=length(p-vec2(0.,-6.));float a=l(p*.5,1.1)*.32+l(p*.1,1.5)*.6;a*=smoothstep(r,r-9.,d)*exp(-d*.035);a+=exp(-abs(d-r)*1.4)*.7*exp(-d*.045);gl_FragColor=vec4(vec3(.12,.76,.72)*a*o,1.);}'}));
  grid.rotation.x=-Math.PI/2;grid.position.y=.012;S.add(grid);

  const hc=document.createElement('canvas');hc.width=hc.height=128;const hx=hc.getContext('2d'),hg=hx.createRadialGradient(64,64,0,64,64,64);hg.addColorStop(0,'#ffffff');hg.addColorStop(.35,'#ffffff55');hg.addColorStop(1,'#ffffff00');hx.fillStyle=hg;hx.fillRect(0,0,128,128);
  const halo=new Mesh(new PlaneGeometry(86,46),new MeshBasicMaterial({map:new CanvasTexture(hc),color:'#1c7d74',transparent:true,opacity:0,depthWrite:false,blending:AdditiveBlending,fog:false}));halo.position.set(0,4,-45);S.add(halo);
  // polvo dorado
  const N=420,ps=new Float32Array(N*3);for(let i=0;i<N;i++){ps[i*3]=(rnd()-.5)*56;ps[i*3+1]=rnd()*15;ps[i*3+2]=(rnd()-.65)*52}
  const pg=new BufferGeometry();pg.setAttribute('position',new Float32BufferAttribute(ps,3));
  const dc=document.createElement('canvas');dc.width=dc.height=32;const dx=dc.getContext('2d'),gr=dx.createRadialGradient(16,16,0,16,16,16);gr.addColorStop(0,'#fff');gr.addColorStop(1,'#0000');dx.fillStyle=gr;dx.fillRect(0,0,32,32);
  const dust=new Points(pg,new PointsMaterial({size:.2,map:new CanvasTexture(dc),color:'#ffcf86',transparent:true,depthWrite:false,blending:AdditiveBlending}));S.add(dust);

  const key=new DirectionalLight('#ffe6bd',1.600);key.position.set(-8,12,14);S.add(key);
  const sw=new PointLight('#ffffff',0,40,1.300),bk=new PointLight('#38C2BA',90,60,1.500);bk.position.set(-3,13,-20);S.add(sw,bk);

  let comp,bloom,dist=30,asp=1;
  function size(w,h,dpr){R.setPixelRatio(dpr);R.setSize(w,h,false);asp=w/h;cam.aspect=asp;
    const f=Math.tan(19*Math.PI/180);dist=Math.max(21.200*(asp<1?1.140:1.480)/2/(f*asp),15);
    if(!comp){comp=new EffectComposer(R,new WebGLRenderTarget(w*dpr,h*dpr,{type:HalfFloatType,samples:2}));comp.addPass(new RenderPass(S,cam));bloom=new UnrealBloomPass(new Vector2(w/2,h/2),.5,.65,.82);comp.addPass(bloom);comp.addPass(new OutputPass())}
    comp.setPixelRatio(dpr);comp.setSize(w,h);bloom.setSize(w*dpr*.5,h*dpr*.5)}

  const gapX=1.930,midY=3.850,roll=-Math.atan2(45.5,76.2);
  function draw(t){
    const o=inOut(seg(t,-.35,RISE)),h=seg(t,RISE-.15,HOLD),d=inCub(seg(t,HOLD,END-.05));
    parts.forEach((p,i)=>{const j=parts.length-1-i,k=1-Math.pow(1-seg(t,.08+j*.17,.98+j*.17),3.500);p.forEach(g=>g.position.y=-8.600*(1-k))});
    const q=seg(t,.95,1.650),b=q<.5?1-Math.pow(q*2,2):.22*(1-Math.pow(q*4-3,2)),y=1.036+11*Math.max(0,b);
    const sz=mix(mix(1,.16,inOut(seg(t,.9,RISE))),2.600,seg(t,HOLD,HOLD+.3));main.scale.z=refl.scale.z=sz;
    dot.position.set(9.401,y,-1.100/sz);dot2.position.copy(dot.position);dot.scale.z=dot2.scale.z=1/sz;dot.visible=dot2.visible=q>0;
    [A,B].forEach((M,i)=>{M.edge.opacity=(1-seg(t,1.200,1.950))*(1-i*.4);M.face.emissiveIntensity=.42*inOut(seg(t,1.300,RISE))*(i?.4:1);M.side.emissiveIntensity=(1.500+d*1.600)*(i?.7:1)});
    grid.material.uniforms.r.value=mix(0,70,1-Math.pow(1-seg(t,0,1.700),2));grid.material.uniforms.o.value=mix(1,.22,seg(t,1.200,RISE));
    halo.material.opacity=.55*seg(t,.9,2.1)*(1-d);
    dust.position.y=t*.5;dust.rotation.y=t*.07;
    sw.position.set(mix(-17,17,inOut(seg(t,1.750,2.500))),7,5);sw.intensity=85*Math.sin(Math.PI*seg(t,1.750,2.500));
    // camara: rodea los edificios, queda de frente y se mete entre dos barras
    S.fog.density=Math.min(.021,.42/dist);
    const az=mix(1.180,0,o),r=mix(asp<1?25:19,dist,o),lz=mix(-5,0,o);
    const fx=Math.sin(az)*r,fy=mix(.9,4.300,o),fz=lz+Math.cos(az)*r;
    const z0=mix(fz,fz*.955,h),ly=mix(3.700,asp<1?3.300:3.100,o);
    cam.position.set(mix(fx,gapX,Math.min(1,d*1.500)),mix(fy,midY,Math.min(1,d*1.500)),mix(z0,-36,d));
    cam.up.set(0,1,0);cam.lookAt(mix(mix(4,0,o),gapX,Math.min(1,d*1.500)),mix(ly,midY,Math.min(1,d*1.500)),mix(lz,-80,Math.min(1,d*3)));
    cam.rotateZ(roll*inOut(seg(t,HOLD+.05,END-.2))+mix(-.07,0,o));
    cam.fov=mix(38,82,d);cam.updateProjectionMatrix();bloom.strength=.5+d*.5;
    comp.render()}
  const px=new Uint8Array(4),gl=R.getContext();const cost=()=>{const a=performance.now();for(let i=0;i<3;i++){draw(.5+i*.6);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)}return(performance.now()-a)/3};
  return{cost,size,draw,END,HOLD,dispose(){R.dispose();R.forceContextLoss()}}
}
export function play(el,done){
  const cv=el.querySelector('canvas'),tg=el.querySelector('.tg');let I,raf,over=0;
  const fin=()=>{if(over)return;over=1;cancelAnimationFrame(raf);done();setTimeout(()=>{try{I.dispose()}catch(e){}},500)};
  try{I=create(cv,el.dataset.svg)}catch(e){return done()}
  let dpr=Math.min(devicePixelRatio||1,1.750,Math.sqrt(1.9e6/(innerWidth*innerHeight)));const rs=()=>I.size(innerWidth,innerHeight,dpr);rs();addEventListener('resize',()=>over||rs());
  I.draw(1);window.__I=I;if(window.__still)return;
  let c=I.cost();for(let i=0;i<3&&c>13&&dpr>.5;i++){dpr=Math.max(.5,dpr*Math.max(.6,Math.sqrt(12/c)));rs();I.draw(1);c=I.cost()}I.draw(0);window.__q=[dpr,c];
  let t0=0,n=0,last=0,slow=0;
  const f=now=>{if(over)return;if(!t0)t0=now;const t=(now-t0)/1000;if(n++>3&&now-last>34&&t<2.4&&++slow>=5&&dpr>.5){slow=0;dpr=Math.max(.5,dpr*.75);rs()}last=now;
    I.draw(Math.min(t,I.END));tg.classList.toggle('on',t>1.850&&t<I.HOLD+.05);
    if(t>I.END-.28)el.classList.add('out');if(t>=I.END)return fin();raf=requestAnimationFrame(f)};
  raf=requestAnimationFrame(f);return fin
}
