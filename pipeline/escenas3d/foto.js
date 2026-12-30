//   --cam '[[0,x,y,z,mx,my,mz],[5,…]]' cambia el recorrido de la cámara (escenas de cod_kit.js)
// Dibuja una escena 3D propia (three.js) y la guarda como imagen o como animación cuadro a cuadro.
//   node foto.js podio.html salida.jpg --mods <carpeta con node_modules/three> [--salto s] [--t s]
//   node foto.js dino.html 'pruebas/hook_%.jpg' --varias 0,1.2,2 --mods <...>   -> varias fotos con una sola carga (mucho más rápido)
//   (pelea.html además necesita --escena hook|carro|revista|combo)
//   node foto.js podio.html <carpeta_salida> --secuencia <segundos> --salto <s> --mods <...>   -> 0001.jpg, 0002.jpg... a 30 fps
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const a=process.argv.slice(2),[esc,out]=a,op=(k,d)=>a.includes('--'+k)?a[a.indexOf('--'+k)+1]:d;
const dir=__dirname,nm=path.resolve(op('mods',dir)),SEG=parseFloat(op('secuencia','0'));
const [AN,AL]=op('tam','1080x1920').split('x').map(Number);   // --tam 1920x1080 para el video largo
const T0=Date.now(),seg=()=>((Date.now()-T0)/1000).toFixed(1)+'s';
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);const f=u.startsWith('/node_modules/')?path.join(nm,u):path.join(dir,u);
 fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':'text/html'});r.end(b);});}).listen(0,async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:AN,height:AL}});p.on('pageerror',e=>console.log('ERROR',e.message));p.on('console',m=>{if(m.text().startsWith('INFO'))console.log(m.text());});
 await p.goto(`http://127.0.0.1:${srv.address().port}/${esc}?salto=${op('salto','0.01')}&t=${op('t','2.2')}&escena=${op('escena','')}&w=${AN}&h=${AL}&cam=${encodeURIComponent(op('cam',''))}`);await p.waitForFunction(()=>document.title==='listo',null,{timeout:180000});
 console.log('cargada en',seg());
 if(SEG>0){fs.mkdirSync(out,{recursive:true});const N=Math.ceil(SEG*30);
  for(let i=parseInt(op('desde','0'));i<Math.min(N,parseInt(op('hasta','99999')));i++){await p.evaluate(t=>window.cuadro(t),i/30);await p.screenshot({path:path.join(out,String(i+1).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92});if(i%60===0)console.log(i,'/',N);}
  console.log('secuencia lista',N,out);}
 else if(a.includes('--varias')){for(const t of op('varias').split(',')){await p.evaluate(t=>window.cuadro(t),parseFloat(t));await p.screenshot({path:out.replace('%',t),type:'jpeg',quality:92});}console.log('listas',seg(),out);}
 else{await p.screenshot({path:out,type:'jpeg',quality:95});console.log('lista',out);}
 await b.close();srv.close();});
