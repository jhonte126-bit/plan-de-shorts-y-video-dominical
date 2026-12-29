// Piezas comunes para escenas 3D propias (three.js + física con cannon-es). Las usan pajaros.html y sanandreas.html.
import * as T from 'three';
import * as C from 'cannon-es';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {Water} from 'three/addons/objects/Water.js';
import {FontLoader} from 'three/addons/loaders/FontLoader.js';
import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
export {T,C};
export const Q=new URLSearchParams(location.search);
// tamaño del cuadro: 1080x1920 (Shorts) o el que pida foto.js con --tam 1920x1080 (video largo)
export const AN=+(Q.get('w')||1080),AL=+(Q.get('h')||1920);
let sem=11;export const R=()=>{sem=(sem*16807)%2147483647;return sem/2147483647;};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=x=>{x=cl(x);return x*x*(3-2*x);},mix=(a,b,k)=>a+(b-a)*k,V=(x,y,z)=>new T.Vector3(x,y,z);
export const tr=(t,a,b)=>sm((t-a)/(b-a));                       // 0→1 suave entre a y b
export const rebote=x=>{x=cl(x);return x===0?0:x===1?1:1-Math.pow(2,-9*x)*Math.cos(x*13);};   // entra con rebote
export const pulso=(d,sube=.06,queda=.05,baja=.16)=>d<0?0:d<sube?sm(d/sube):d<sube+queda?1:1-sm((d-sube-queda)/baja);
export const r=new T.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
r.setSize(AN,AL,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=.95;
export const s=new T.Scene();s.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;s.environmentIntensity=.35;
export const cam=new T.PerspectiveCamera(36,AN/AL,.1,300);
export const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.6,...o});
export const luz=(c,i=2)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
const PI=Math.PI;
const M=m=>typeof m==='string'?mat(m):m;
const pon=(k,x,y,z)=>{k.position.set(x,y,z);k.castShadow=k.receiveShadow=true;return k;};
export const caja=(w,h,d,m,x=0,y=0,z=0,rad=.05)=>pon(new T.Mesh(new RoundedBoxGeometry(w,h,d,3,Math.min(rad,w/2.1,h/2.1,d/2.1)),M(m)),x,y,z);
export const bola=(q,m,x=0,y=0,z=0)=>pon(new T.Mesh(new T.SphereGeometry(q,32,24),M(m)),x,y,z);
export const cil=(a,b,h,m,x=0,y=0,z=0,n=28)=>pon(new T.Mesh(new T.CylinderGeometry(a,b,h,n),M(m)),x,y,z);
export const cono=(a,h,m,x=0,y=0,z=0,n=20)=>pon(new T.Mesh(new T.ConeGeometry(a,h,n),M(m)),x,y,z);
export const grupo=(...k)=>{const g=new T.Group();if(k.length)g.add(...k);return g;};
export const lienzo=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),c);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t;};
export const rad=lienzo(128,128,g=>{const q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,.9)');q.addColorStop(.4,'rgba(255,255,255,.35)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128);});
export function aura(c,x,y,z,w,o){const p=new T.Sprite(new T.SpriteMaterial({map:rad,color:c,transparent:true,opacity:o,blending:T.AdditiveBlending,depthWrite:false,fog:false}));p.position.set(x,y,z);p.scale.set(w,w,1);s.add(p);return p;}
export const foco=(c,i,x,y,z,tx=0,ty=1.5,tz=0,sombra=true)=>{const k=new T.SpotLight(c,i,60,.7,.6);k.position.set(x,y,z);k.target.position.set(tx,ty,tz);s.add(k,k.target);if(sombra){k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0005;}return k;};
export const punto=(c,i,x,y,z,d=20)=>{const k=new T.PointLight(c,i,d);k.position.set(x,y,z);s.add(k);return k;};
export function sol(c='#fff3d6',i=3,x=-6,y=11,z=8,amp=11){const k=new T.DirectionalLight(c,i);k.position.set(x,y,z);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0006;k.shadow.normalBias=.03;Object.assign(k.shadow.camera,{left:-amp,right:amp,top:amp,bottom:-amp,far:60});s.add(k,k.target);return k;}
export const cielo=(...cs)=>{s.background=lienzo(16,512,g=>{const q=g.createLinearGradient(0,0,0,512);cs.forEach(([p,c])=>q.addColorStop(p,c));g.fillStyle=q;g.fillRect(0,0,16,512);});};
// baja(D): corre la imagen D píxeles hacia abajo para que la acción quede debajo de los subtítulos (y > 1190)
export const baja=D=>cam.setViewOffset(AN,AL,0,-D,AN,AL);
export function mira(x,y,z,tx,ty,tz){cam.position.set(x,y,z);cam.lookAt(tx,ty,tz);}
export const golpeCam=(t,L,A=.16)=>{let x=0,y=0;for(const g of L){const d=t-g;if(d>=0&&d<.3){const f=A*(1-d/.3);x+=f*Math.sin(d*90);y+=f*Math.cos(d*75);}}return [x,y];};
// --- chispas y confeti (deterministas) ---
const CH=[],chG=new T.BoxGeometry(.09,.09,.34);
export function chispa(t0,pos,color,n=26,f=1,o={}){for(let i=0;i<n;i++){const m=new T.Mesh(chG,new T.MeshBasicMaterial({color:i%3?color:'#ffffff'}));const a=R()*6.283,b=R()*2-1,v=(2.4+R()*5)*f;CH.push({m,t0,p:pos,v:V(Math.cos(a)*v,Math.abs(b)*v+.8,Math.sin(a)*v*.8),d:.35+R()*.45});m.visible=false;s.add(m);}
 if(o.soloChispas)return;
 const e=new T.Mesh(new T.IcosahedronGeometry(.34*f,0),new T.MeshBasicMaterial({color:'#fff6c8',transparent:true}));CH.push({m:e,t0,p:pos,flash:1,d:.14});e.visible=false;s.add(e);
 const an=new T.Mesh(new T.TorusGeometry(1,.05,8,40),new T.MeshBasicMaterial({color,transparent:true}));CH.push({m:an,t0,p:pos,aro:1,d:.32,f});an.visible=false;s.add(an);}
export function confeti(t0,pos,n=120,cols=['#ffd21f','#22c55e','#22d3ee','#ff4d6d','#ffffff'],f=1){const g=new T.PlaneGeometry(.13,.2);for(let i=0;i<n;i++){const c=cols[i%cols.length],m=new T.Mesh(g,new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:.4,side:2}));const a=R()*6.283,v=(1.4+R()*3.4)*f;CH.push({m,t0,p:pos,conf:1,x:Math.cos(a)*v*.8,z:Math.sin(a)*v*.6,y:(2+R()*4)*f,a:R()*9,b:R()*9,d:3.2});m.visible=false;s.add(m);}}
// humo: bolas que crecen y suben. o={color,n,dura,r,sube,abre,cada}
export function humo(t0,t1,pos,o={}){const c={color:'#9ca3af',cada:.07,dura:1.3,r:.35,sube:1.6,abre:.7,op:.85,...o};const g=new T.IcosahedronGeometry(1,1);
 for(let x=t0;x<t1;x+=c.cada){const m=new T.Mesh(g,new T.MeshStandardMaterial({color:c.color,roughness:1,transparent:true,flatShading:true,emissive:c.brilla||'#000000',emissiveIntensity:c.brilla?1.6:0}));CH.push({m,t0:x,p:pos,humo:c,d:c.dura*(.7+R()*.6),x:(R()-.5)*2*c.abre,z:(R()-.5)*2*c.abre*.6,k:.6+R()*.8,a:R()*6});m.visible=false;s.add(m);}}
export function chispas(t){for(const q of CH){const d=t-q.t0,m=q.m;if(d<0||d>q.d){m.visible=false;continue;}m.visible=true;const k=d/q.d,p=typeof q.p==='function'?q.p(q.t0):q.p;
 if(q.flash){m.position.copy(p);m.scale.setScalar(.6+.9*k);m.rotation.set(k*2,k*3,0);m.material.opacity=1-k;}
 else if(q.aro){m.position.copy(p);m.scale.setScalar((.25+.95*k)*q.f);m.lookAt(cam.position);m.material.opacity=1-k;}
 else if(q.conf){const f=1-Math.exp(-2.2*d);m.position.set(p.x+q.x*f,p.y+q.y*f*.55-.75*d*d,p.z+q.z*f);m.rotation.set(q.a+d*7,q.b+d*5,d*3);}
 else if(q.humo){const h=q.humo,f=1-Math.exp(-2.4*d);m.position.set(p.x+q.x*f,p.y+h.sube*d*q.k,p.z+q.z*f);m.scale.setScalar(h.r*q.k*(.35+1.1*Math.sqrt(k)));m.rotation.set(q.a+d,q.a,d);m.material.opacity=h.op*(1-k*k);}
 else{m.position.set(p.x+q.v.x*d,p.y+q.v.y*d-6*d*d,p.z+q.v.z*d);m.lookAt(p);m.scale.setScalar(1-k*.8);}}}
// --- física: se simula una vez al cargar y luego se reproduce exacta en cualquier t ---
export class Mundo{constructor(g=-13){this.w=new C.World({gravity:new C.Vec3(0,g,0),allowSleep:true});this.w.solver.iterations=20;this.w.defaultContactMaterial.friction=.45;this.w.defaultContactMaterial.restitution=.12;this.L=[];this.ev=[];}
 suelo(y=0){const b=new C.Body({mass:0,shape:new C.Plane()});b.quaternion.setFromEuler(-Math.PI/2,0,0);b.position.y=y;this.w.addBody(b);return b;}
 fijo(w,h,d,x,y,z){const b=new C.Body({mass:0,shape:new C.Box(new C.Vec3(w/2,h/2,d/2))});b.position.set(x,y,z);this.w.addBody(b);return b;}
 caja(malla,w,h,d,masa,o={}){const b=new C.Body({mass:masa,shape:new C.Box(new C.Vec3(w/2,h/2,d/2))});return this.mete(malla,b,o);}
 bola(malla,q,masa,o={}){return this.mete(malla,new C.Body({mass:masa,shape:new C.Sphere(q)}),o);}
 mete(malla,b,o){b.position.set(malla.position.x,malla.position.y,malla.position.z);b.quaternion.set(malla.quaternion.x,malla.quaternion.y,malla.quaternion.z,malla.quaternion.w);b.linearDamping=o.freno??.02;b.angularDamping=o.giro??.08;b.sleepSpeedLimit=.12;b.sleepTimeLimit=.4;if(o.duerme!==false)b.sleep();this.w.addBody(b);this.L.push({m:malla,b,F:[]});return b;}
 en(t,f){this.ev.push([t,f]);}
 graba(dur){const h=1/240,N=Math.ceil(dur*240);this.dur=dur;for(let i=0;i<=N;i++){const t=i*h;for(const e of this.ev)if(!e[2]&&t>=e[0]){e[2]=1;e[1]();}if(i%4===0)for(const o of this.L){const p=o.b.position,q=o.b.quaternion;o.F.push([p.x,p.y,p.z,q.x,q.y,q.z,q.w]);}this.w.step(h);}}
 pon(t){const f=cl(t*60,0,this.L[0].F.length-1.001),i=Math.floor(f),k=f-i,q=new T.Quaternion();for(const o of this.L){const a=o.F[i],b=o.F[i+1];o.m.position.set(mix(a[0],b[0],k),mix(a[1],b[1],k),mix(a[2],b[2],k));o.m.quaternion.set(a[3],a[4],a[5],a[6]).slerp(q.set(b[3],b[4],b[5],b[6]),k);}}}
// --- persona de bloques, mira hacia +x ---
export function persona(o){const g=grupo(),neg=mat('#15131c'),traje=mat(o.traje),piel=mat(o.piel),pan=mat(o.pantalon||o.traje),pelo=mat(o.pelo||'#1c1717'),mano=mat(o.guante||o.piel),cuerpo=grupo();g.add(cuerpo);
 cuerpo.add(caja(.62,1.05,.92,traje,0,1.85,0));if(o.cinta)cuerpo.add(caja(.66,.14,.96,o.cinta,0,1.4,0));if(o.falda)cuerpo.add(caja(.74,.5,1.02,o.falda,0,1.25,0));if(o.delantal)cuerpo.add(caja(.04,.95,.66,o.delantal,.32,1.7,0,.02));if(o.abrigo)cuerpo.add(caja(.7,.75,1.0,traje,0,1.12,0,.06),caja(.05,.5,.36,'#e5e7eb',.3,2.12,0,.02),caja(.06,.44,.1,'#b91c1c',.33,2.08,0,.02));
 const cab=grupo();cab.position.set(.03,2.42,0);cuerpo.add(cab);cab.add(caja(.66,.66,.68,piel,0,.34,0,.09));
 const oj=[.16,-.16].map(z=>{const e=caja(.05,.16,.1,neg,.335,.38,z,.02);cab.add(e);return e;}),boca=caja(.04,.05,.2,neg,.335,.14,0,.02);cab.add(boca);
 if(o.casco){const vi=bola(.66,new T.MeshPhysicalMaterial({color:'#bae6fd',transparent:true,opacity:.2,roughness:.04,clearcoat:1,depthWrite:false}),.02,.36,0);vi.castShadow=false;cab.add(vi,caja(.74,.2,.76,pelo,-.02,.62,0,.08),caja(.2,.5,.74,pelo,-.27,.42,0,.07));const cu=new T.Mesh(new T.TorusGeometry(.5,.1,12,36),mat('#f1f5f9'));cu.rotation.x=Math.PI/2;cu.position.set(.02,-.1,0);cu.castShadow=true;cab.add(cu);cuerpo.add(caja(.42,.95,.8,'#dbe3ea',-.45,1.95,0,.1),caja(.05,.3,.5,'#94a3b8',.32,1.9,0,.02));}
 else{cab.add(caja(.74,.22,.76,pelo,-.02,.7,0,.08),caja(.2,.5,.74,pelo,-.29,.46,0,.07));if(o.largo)cab.add(caja(.24,.95,.8,pelo,-.3,.18,0,.09));if(o.mono)cab.add(bola(.24,pelo,-.2,.95,0));}
 if(o.sombrero){const h=mat(o.sombrero,{roughness:.8});cab.add(cil(.68,.68,.07,h,0,.68,0),cil(.36,.43,.36,h,0,.88,0),cil(.435,.44,.09,mat('#7f1d1d'),0,.76,0));}
 if(o.lentes)cab.add(caja(.08,.18,.6,neg,.34,.4,0,.03));if(o.gorra){cab.add(caja(.74,.2,.76,o.gorra,0,.74,0,.08),caja(.36,.06,.66,o.gorra,.48,.66,0,.03));}
 const brazo=z=>{const b=grupo();b.position.set(0,2.24,z);b.add(caja(.3,.8,.3,traje,0,-.32,0,.08),caja(.32,.3,.32,mano,0,-.82,0,.1));cuerpo.add(b);return b;};
 const pierna=z=>{const b=grupo();b.position.set(0,1.32,z);b.add(caja(.4,1.08,.38,pan,0,-.52,0,.07),caja(.62,.24,.42,o.zapato||'#15131c',.09,-1.18,0,.07));g.add(b);return b;};
 return {g,cuerpo,cab,oj,boca,bI:brazo(.6),bD:brazo(-.6),pI:pierna(.25),pD:pierna(-.25)};}
// --- letras con volumen de verdad. Antes: await fuente(). letras('HOLA',alto,fondo,color) -> grupo centrado; g.L = un grupo por letra (gira y escala sobre su base)
let FU=null;export async function fuente(){FU=await new FontLoader().loadAsync('./node_modules/three/examples/fonts/droid/droid_sans_bold.typeface.json');}
const LG={};const geoLetra=(ch,h,p)=>{const k=ch+h+'_'+p;if(!LG[k]){const g=new TextGeometry(ch,{font:FU,size:h,depth:p,curveSegments:5,bevelEnabled:true,bevelThickness:h*.05,bevelSize:h*.035,bevelSegments:2});g.computeBoundingBox();LG[k]=g;}return LG[k];};
export function letras(tx,h=1,p=.3,m='#ffffff',aire=.1){const g=grupo(),L=[],mt=M(m);let x=0;for(const ch of tx){if(ch===' '){x+=h*.45;continue;}const ge=geoLetra(ch,h,p),b=ge.boundingBox,w=b.max.x-b.min.x,k=new T.Mesh(ge,mt),q=grupo(k);k.position.set(-w/2-b.min.x,0,-p/2);k.castShadow=k.receiveShadow=true;q.position.x=x+w/2;x+=w+h*aire;L.push(q);g.add(q);}x-=h*aire;L.forEach(q=>q.position.x-=x/2);g.L=L;g.ancho=x;return g;}
// contador de cifras con volumen y puntos de miles: c.pon(17000000)
export function contador(n,h=.6,p=.2,m='#ffffff'){const g=grupo(),q=grupo(),mt=M(m),C=[],P=[];g.add(q);let x=0;const pa=h*.82,pu=h*.36;for(let i=0;i<n;i++){if(i&&i%3===0){const k=new T.Mesh(geoLetra('.',h,p),mt),b=k.geometry.boundingBox;x+=pu;k.position.set(-x+pa/2+pu/2-(b.max.x+b.min.x)/2,0,-p/2);k.castShadow=true;q.add(k);P.push([i,k]);}const D=[];for(let d=0;d<10;d++){const ge=geoLetra(String(d),h,p),b=ge.boundingBox,k=new T.Mesh(ge,mt);k.position.set(-x-(b.max.x+b.min.x)/2,0,-p/2);k.castShadow=true;k.visible=false;q.add(k);D.push(k);}C.push(D);x+=pa;}
 return {g,pon(v){const t=String(Math.max(0,Math.round(v))),N=Math.min(n,t.length);C.forEach((D,i)=>D.forEach((k,d)=>k.visible=i<N&&+t[t.length-1-i]===d));P.forEach(([i,k])=>k.visible=N>i);q.position.x=((N-1)*pa+Math.floor((N-1)/3)*pu)/2;}};}
// cielo que cambia de color en vivo: const c=cieloVivo(); c(arriba,medio,abajo)
export function cieloVivo(z=-90){const m=new T.Mesh(new T.PlaneGeometry(260,200),new T.ShaderMaterial({depthWrite:false,fog:false,toneMapped:false,uniforms:{a:{value:new T.Color()},b:{value:new T.Color()},c:{value:new T.Color()}},vertexShader:'varying float y;void main(){vec4 p=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_Position=p;y=p.y/p.w*.5+.5;}',fragmentShader:'uniform vec3 a,b,c;varying float y;void main(){gl_FragColor=vec4(y>.45?mix(b,a,(y-.45)/.55):mix(c,b,y/.45),1.);}'}));m.position.z=z;m.renderOrder=-10;m.frustumCulled=false;s.add(m);return (a,b,c)=>{m.material.uniforms.a.value.set(a);m.material.uniforms.b.value.set(b);m.material.uniforms.c.value.set(c);};}
export const mezcla=(a,b,k)=>'#'+new T.Color(a).lerp(new T.Color(b),cl(k)).getHexString();
// --- dinosaurio de bloques propio, mira hacia +x. D.man = mandíbula (rotation.z<0 abre), D.cola = 5 tramos
export function dinosaurio(o={}){const C=mat(o.color||'#43c463',{roughness:.5}),D=mat(o.oscuro||'#2f9e4d',{roughness:.55}),B=mat('#ffe7a8'),N=mat(o.puas||'#ff8a2b'),W=mat('#ffffff',{roughness:.35}),K=mat('#14121b',{roughness:.25}),G=mat('#e2475f');
 const g=grupo(),cu=grupo();g.scale.setScalar(o.talla||.7);cu.position.y=1.42;g.add(cu);cu.add(caja(1.7,1.16,1.04,C,-.02,.14,0,.36),caja(1.08,1.2,.96,C,.6,.6,0,.34),caja(.34,1.2,.72,B,1.0,.42,0,.14),caja(.9,.3,.74,B,.5,-.32,0,.14));const cue=caja(.72,.86,.72,C,1.0,1.28,0,.2);cue.rotation.z=-.22;cu.add(cue);
 [[-.62,.76,.17,.4],[-.18,.84,.2,.5],[.24,1.12,.2,.52],[.55,1.5,.18,.46]].forEach(([x,y,q,h])=>{const k=cono(q,h,N,x,y+h*.28,0,4);k.rotation.z=.3;cu.add(k);});
 const cab=grupo();cab.position.set(1.12,1.66,0);cu.add(cab);cab.add(caja(.98,.78,.98,C,.06,.42,0,.2),caja(1.0,.46,.84,C,.86,.36,0,.17),caja(.1,.08,.1,K,1.34,.5,.2,.02),caja(.1,.08,.1,K,1.34,.5,-.2,.02));const pc=cono(.17,.42,N,-.4,.78,0,4);pc.rotation.z=.75;cab.add(pc);
 for(const z of [.3,-.3])for(let i=0;i<4;i++){const d=cono(.055,.15,W,.62+i*.21,.1,z*1.15,5);d.rotation.x=PI;cab.add(d);}
 const oj=[.33,-.33].map(z=>{const e=grupo();e.position.set(.2,.84,z);const pu=bola(.125,K,.17,.02,z>0?.1:-.1),br=bola(.04,luz('#ffffff',1),.27,.09,z>0?.13:-.07);e.add(bola(.25,W),pu,br);const ce=new T.Mesh(new T.SphereGeometry(.272,26,12,0,2*PI,0,1.15),D);ce.castShadow=true;ce.rotation.z=.45;e.add(ce);e.ce=ce;e.pu=pu;cab.add(e);return e;});
 const man=grupo();man.position.set(.3,.16,0);cab.add(man);man.add(caja(1.1,.2,.74,D,.52,-.1,0,.08),caja(.8,.07,.42,G,.5,.02,0,.03));for(const z of [.27,-.27])for(let i=0;i<3;i++)man.add(cono(.045,.12,W,.55+i*.22,.05,z,5));
 const cola=[];let p=cu;[[.95,.8,.8],[.82,.62,.64],[.7,.46,.48],[.58,.32,.34],[.46,.2,.22]].forEach(([l,h,d],i)=>{const q=grupo();q.position.set(i?-[.95,.82,.7,.58,.46][i-1]*.86:-.68,i?0:.16,0);q.add(caja(l,h,d,C,-l*.42,0,0,Math.min(h,d)*.28));if(i<4){const k=cono(.15-.02*i,.36-.05*i,N,-l*.42,h/2+.08,0,4);k.rotation.z=.35;q.add(k);}p.add(q);p=q;cola.push(q);});
 const brazo=z=>{const b=grupo();b.position.set(.98,.72,z);b.add(caja(.2,.46,.2,D,.06,-.18,0,.06),caja(.3,.16,.18,D,.2,-.4,0,.05));b.rotation.z=.5;cu.add(b);return b;};
 const pierna=z=>{const a=grupo(),b=grupo();a.position.set(-.12,1.34,z);a.add(caja(.74,.86,.42,D,0,-.24,0,.17));b.position.set(-.08,-.62,0);b.add(caja(.32,.62,.32,D,0,-.2,0,.08),caja(.74,.2,.46,D,.16,-.56,0,.07));for(const y of [-.14,0,.14])b.add(cono(.05,.13,W,.55,-.58,y,5));b.children.slice(-3).forEach(c=>c.rotation.z=-PI/2);a.add(b);a.rod=b;g.add(a);return a;};
 return {g,cu,cab,man,oj,cola,bI:brazo(.52),bD:brazo(-.52),pI:pierna(.34),pD:pierna(-.34),mats:[C,D]};}
// pose de carrera; v = velocidad del paso, q = amplitud
export function trota(D,t,v=15,q=1){const a=t*v;[[D.pI,0],[D.pD,PI]].forEach(([p,f])=>{p.rotation.z=.85*q*Math.sin(a+f);p.rod.rotation.z=-q*(.35+.75*Math.max(0,Math.cos(a+f+.3)));});D.cu.position.y=1.42+.1*q*Math.abs(Math.sin(a));D.cu.rotation.z=-.1*q+.03*Math.sin(a*2);D.cab.rotation.z=.1*q-.05*q*Math.sin(a*2+.6);D.cola.forEach((c,i)=>{c.rotation.y=.12*q*Math.sin(a-i*.7);c.rotation.z=.05*Math.sin(a*2-i*.6)-.03;});D.bI.rotation.z=.5+.3*q*Math.sin(a*2);D.bD.rotation.z=.5-.3*q*Math.sin(a*2);}
// --- soldado espacial de bloques propio (blanco y naranja), mira hacia +x (rotation.y negativa = hacia la cámara). S.casco sube y sale; S.casco2 = el de abajo; S.gorro = gorro de Navidad
export function soldado(o={}){const W=mat(o.color||'#e8edf3',{roughness:.35,metalness:.15}),O=mat(o.raya||'#ff7a1a',{roughness:.4}),G=mat('#2b303b',{roughness:.6}),N=mat('#12141b',{roughness:.5}),Vi=new T.MeshStandardMaterial({color:'#06222b',emissive:'#19d3ff',emissiveIntensity:.55,roughness:.12,metalness:.3});
 const g=grupo(),cu=grupo();g.add(cu);cu.add(caja(.62,1.05,.95,G,0,1.85,0,.12),caja(.34,.62,1.02,W,.22,2.04,0,.12),caja(.36,.16,.5,O,.27,1.98,0,.05),caja(.3,.34,.7,W,.2,1.58,0,.09),caja(.7,.16,1.0,O,0,1.36,0,.05),caja(.42,.95,.82,W,-.42,1.95,0,.14),cil(.1,.1,.62,O,-.62,2.0,.22),cil(.1,.1,.62,O,-.62,2.0,-.22),bola(.07,luz('#19d3ff',2),.41,2.2,.28));
 const cab=grupo();cab.position.set(.03,2.46,0);cu.add(cab);cab.add(cil(.2,.24,.2,N,0,-.02,0));
 const hazC=(m,r2,v)=>{const c=grupo();c.add(caja(.88,.8,.86,m,0,.4,0,.26),caja(.3,.24,.6,m,.36,.13,0,.1),caja(.16,.34,.7,v,.4,.44,0,.1),caja(.96,.12,.2,r2,-.02,.78,0,.06));for(const z of [.45,-.45]){const e=cil(.17,.17,.1,r2,-.04,.38,z);e.rotation.x=PI/2;c.add(e);}return c;};
 const casco=hazC(W,O,Vi),casco2=hazC(mat('#ff7a1a',{roughness:.35}),mat('#ffffff'),new T.MeshStandardMaterial({color:'#1b1030',emissive:'#ff3df0',emissiveIntensity:.5,roughness:.12}));casco2.scale.setScalar(.84);casco2.visible=false;cab.add(casco,casco2);
 const go=grupo(),ro=mat('#dc2626',{roughness:.85}),bl=mat('#ffffff',{roughness:1});go.add(cil(.5,.52,.2,bl,0,0,0),cono(.46,.62,ro,-.03,.36,0));const pu=grupo(cono(.24,.5,ro,0,.2,0),bola(.15,bl,0,.5,0));pu.position.set(-.08,.52,0);pu.rotation.z=1.15;go.add(pu);go.position.set(-.04,.84,0);go.rotation.z=.12;go.visible=false;casco.add(go);
 const brazo=z=>{const b=grupo(),a2=grupo();b.position.set(0,2.24,z);b.add(caja(.28,.52,.28,G,0,-.2,0,.08),caja(.46,.4,.44,W,0,.02,z>0?.05:-.05,.14),caja(.48,.1,.46,O,0,-.08,z>0?.05:-.05,.04));a2.position.y=-.42;a2.add(caja(.32,.46,.34,W,0,-.2,0,.1),caja(.3,.28,.3,N,0,-.5,0,.09));b.add(a2);b.codo=a2;cu.add(b);return b;};
 const pierna=z=>{const b=grupo();b.position.set(0,1.32,z);b.add(caja(.38,1.05,.36,G,0,-.5,0,.08),caja(.3,.4,.4,W,.1,-.3,0,.09),caja(.3,.42,.42,W,.1,-.82,0,.09),caja(.2,.14,.36,O,.2,-.56,0,.05),caja(.64,.26,.44,W,.09,-1.18,0,.09));g.add(b);return b;};
 return {g,cu,cab,casco,casco2,gorro:go,visor:Vi,bI:brazo(.66),bD:brazo(-.66),pI:pierna(.25),pD:pierna(-.25)};}
// anillo gigante en el espacio (mundo por dentro, metal por fuera). radio q, ancho h
export function anilloMundo(q=5,h=1.3){const g=grupo(),ti=lienzo(2048,256,(c,k)=>{c.fillStyle='#1c6fb8';c.fillRect(0,0,2048,256);const L=[];for(let i=0;i<70;i++)L.push([R()*2048,R()*256,30+R()*120,14+R()*50]);const pi=(x,y,a,b,f)=>{c.fillStyle=f;for(const d of [-2048,0,2048]){c.beginPath();c.ellipse(x+d,y,a,b,0,0,7);c.fill();}};L.forEach(([x,y,a,b],i)=>pi(x,y,a,b,i%3?'#3f9a4c':'#d3b06a'));L.forEach(([x,y,a,b],i)=>i%2&&pi(x+8,y-5,a*.55,b*.5,'#2c7a3b'));for(let i=0;i<46;i++)pi(R()*2048,R()*256,30+R()*90,4+R()*9,'rgba(255,255,255,.75)');}),te=lienzo(2048,256,c=>{c.fillStyle='#8c97a8';c.fillRect(0,0,2048,256);for(let i=0;i<64;i++){c.fillStyle=['#7a8596','#9aa5b5','#6b7687','#a9b4c3'][i%4];c.fillRect(i*32+2,8,28,110+((i*37)%60));c.fillRect(i*32+2,130+((i*37)%60),28,110-((i*37)%60));}c.fillStyle='#4fd8ff';for(let i=0;i<64;i+=2)c.fillRect(i*32+10,122,14,5);});
 const de=new T.Mesh(new T.CylinderGeometry(q,q,h,160,1,true),new T.MeshStandardMaterial({map:ti,side:1,roughness:.8,emissive:'#ffffff',emissiveMap:ti,emissiveIntensity:.28})),fu=new T.Mesh(new T.CylinderGeometry(q*1.035,q*1.035,h,160,1,true),new T.MeshStandardMaterial({map:te,roughness:.45,metalness:.5,emissive:'#4fd8ff',emissiveMap:te,emissiveIntensity:.05}));g.add(de,fu);
 for(const y of [h/2,-h/2]){const b=new T.Mesh(new T.RingGeometry(q*.985,q*1.04,160),new T.MeshStandardMaterial({color:'#7f8a9a',side:2,roughness:.75,metalness:.15}));b.rotation.x=PI/2;b.position.y=y;g.add(b);}
 g.dentro=de;g.fuera=fu;return g;}
// --- mar con reflejos de verdad. Devuelve t=>mueve las olas. o={color,sol:[x,y,z],solColor,y,olas,vel}
export function mar(o={}){const N=256,H=(x,y)=>{let h=0;for(const [a,b,k,f] of [[1,2,.9,.3],[3,-1,.7,1.7],[-2,5,.5,2.9],[6,3,.34,.8],[-7,4,.28,4.1],[9,-8,.2,5.3],[13,6,.13,2.2],[-11,15,.1,3.6],[21,-9,.07,1.1],[17,23,.05,.4]])h+=k*Math.sin(6.28318*(a*x+b*y)/N+f+1.3*Math.sin(6.28318*(b*x-a*y)/N));return h;};
 const d=new Uint8Array(N*N*4);for(let y=0;y<N;y++)for(let x=0;x<N;x++){const nx=(H(x-1,y)-H(x+1,y))*2.6,ny=(H(x,y-1)-H(x,y+1))*2.6,l=Math.hypot(nx,ny,1),i=(y*N+x)*4;d[i]=(nx/l*.5+.5)*255;d[i+1]=(ny/l*.5+.5)*255;d[i+2]=(1/l*.5+.5)*255;d[i+3]=255;}
 const tx=new T.DataTexture(d,N,N);tx.wrapS=tx.wrapT=T.RepeatWrapping;tx.magFilter=T.LinearFilter;tx.minFilter=T.LinearMipmapLinearFilter;tx.generateMipmaps=true;tx.needsUpdate=true;
 const w=new Water(new T.PlaneGeometry(240,160),{textureWidth:640,textureHeight:640,waterNormals:tx,sunDirection:V(...(o.sol||[.4,.5,-.8])).normalize(),sunColor:o.solColor||'#ffe2b0',waterColor:o.color||'#0b5c7a',distortionScale:o.olas??2.2,fog:!!s.fog});
 w.rotation.x=-Math.PI/2;w.position.y=o.y||0;w.material.uniforms.size.value=o.talla||3.2;s.add(w);return t=>{w.material.uniforms.time.value=t*(o.vel??.55);};}
// --- nieve que cae sin fin (todas las bolitas en una sola malla)
export function nieve(n=260,w=[13,11,12],c=[0,4.5,1],q=.045,vel=1){const m=new T.InstancedMesh(new T.SphereGeometry(q,6,5),new T.MeshBasicMaterial({color:'#ffffff',fog:false}),n),D=[],M4=new T.Matrix4();m.frustumCulled=false;for(let i=0;i<n;i++)D.push([(R()-.5)*w[0],R()*w[1],(R()-.5)*w[2],(.8+R()*1.1)*vel,R()*6,.6+R()*.9]);s.add(m);
 return t=>{D.forEach(([x,y,z,v,f,k],i)=>{M4.makeScale(k,k,k);M4.setPosition(c[0]+x+.3*Math.sin(t*1.1+f),c[1]-w[1]/2+(((y-t*v)%w[1])+w[1])%w[1],c[2]+z+.2*Math.cos(t*.9+f));m.setMatrixAt(i,M4);});m.instanceMatrix.needsUpdate=true;};}
// --- letrero con texto. f(g,c) dibuja sobre un lienzo; devuelve la malla plana
export function placa(w,h,px,f,o={}){const tx=lienzo(px,Math.round(px*h/w),f),m=new T.Mesh(new T.PlaneGeometry(w,h),o.brilla?new T.MeshBasicMaterial({map:tx,transparent:true,toneMapped:false,fog:false,side:2}):new T.MeshStandardMaterial({map:tx,transparent:true,roughness:.7,side:2}));m.tx=tx;return m;}
// --- filtro "consola vieja": f.retro=t=>0..1 (pixeles grandes, pocos colores y líneas de tele)
const RETRO={uniforms:{tDiffuse:{value:null},k:{value:0},px:{value:8}},vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`uniform sampler2D tDiffuse;uniform float k,px;varying vec2 vUv;
 float b2(vec2 a){a=floor(a);return fract(a.x*.5+a.y*a.y*.75);}float by(vec2 a){return b2(a*.5)*.25+b2(a)-.47;}
 void main(){if(k<.01){gl_FragColor=texture2D(tDiffuse,vUv);return;}vec2 R=vec2(${AN}.,${AL}.);float P=mix(1.,px,k);vec2 c=floor(vUv*R/P),u=(c+.5)*P/R;vec3 a=texture2D(tDiffuse,u).rgb;float n=mix(64.,15.,k);vec3 q=floor(a*n+.5+by(c)*.9)/n;q=mix(vec3(dot(q,vec3(.3,.6,.1))),q,1.+.12*k);float l=mod(floor(vUv.y*R.y/P),2.);q*=1.-.05*k*l;vec2 d=vUv-.5;q*=1.-.35*k*dot(d,d);gl_FragColor=vec4(q,1.);}`};
// un solo píxel defectuoso (NaN) se volvía un cuadro negro enorme al pasar por el brillo: aquí se limpia antes
const LIMPIA={uniforms:{tDiffuse:{value:null}},vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D tDiffuse;varying vec2 vUv;void main(){vec4 c=texture2D(tDiffuse,vUv);bool m=isnan(c.r)||isnan(c.g)||isnan(c.b)||isinf(c.r)||isinf(c.g)||isinf(c.b);if(m){vec2 d=vec2(2./1080.,0.);c=texture2D(tDiffuse,vUv+d);if(isnan(c.r+c.g+c.b)||isinf(c.r+c.g+c.b))c=vec4(.5,.5,.5,1.);}gl_FragColor=vec4(min(c.rgb,vec3(60.)),1.);}'};
export function arranca(E,bloom=[.22,.5,.92]){const f=E[Q.get('escena')||Object.keys(E)[0]]();
 const co=new EffectComposer(r);co.setSize(AN,AL);co.addPass(new RenderPass(s,cam));co.addPass(new ShaderPass(LIMPIA));co.addPass(new UnrealBloomPass(new T.Vector2(AN,AL),...(f.bloom||bloom)));co.addPass(new OutputPass());let rp=null;if(f.retro){rp=new ShaderPass(RETRO);co.addPass(rp);}
 window.cuadro=t=>{f(t);if(rp){rp.uniforms.k.value=f.retro(t);rp.uniforms.px.value=f.px||8;}co.render();};window.cuadro(parseFloat(Q.get('t')||'2'));document.title='listo';}
window.escena=s;
