// Kullanim: node render3d.js zaman_cizelgesi.json cikti_klasoru W H bolum_modulu [paralel] [ornek_sahne ornek_t]
// Her sahneyi kare kare cizer, ffmpeg ile s00.mp4 ... dosyalarina yazar. Ornek modu: tek kare PNG/JPG.
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path'),cp=require('child_process');
const [,,tlp,outd,Ws,Hs,ep,par='3',stillScene,stillT]=process.argv;const W=+Ws,H=+Hs,FPS=30,STEP=+(process.env.K3D_STEP||1);const tl=JSON.parse(fs.readFileSync(tlp));
const root=__dirname;const types={'.js':'text/javascript','.html':'text/html','.json':'application/json'};
const srv=http.createServer((rq,rs)=>{let p=decodeURIComponent(rq.url.split('?')[0]);const f=path.join(root,p==='/'?'sayfa.html':p);
  fs.readFile(f,(e,d)=>{if(e){rs.writeHead(404);rs.end();return}rs.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});rs.end(d)})}).listen(0);
(async()=>{await new Promise(r=>srv.on('listening',r));const port=srv.address().port;
  const b=await chromium.launch({args:['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  fs.mkdirSync(outd,{recursive:true});
  const mk=async()=>{const p=await b.newPage({viewport:{width:W,height:H}});p.on('pageerror',e=>{console.log('SAYFA HATASI:',e.message)});p.on('console',m=>{if(m.type()==='error')console.log('C:',m.text())});
    await p.goto(`http://localhost:${port}/sayfa.html?w=${W}&h=${H}&ep=${ep}`);await p.waitForFunction('window.__ready',{timeout:120000});return p};
  if(stillScene!==undefined){const i=tl.findIndex(s=>s.js===stillScene);const s=tl[i],p=await mk();await p.evaluate(([n,pr])=>window.loadScene(n,pr),[s.js,s.params]);
    const t=+stillT;const d=await p.evaluate(([t,du,c,l])=>window.drawFrame(t,du,c,l),[t,s.dur,s.cues,s.lens]);fs.writeFileSync(outd+'/still.jpg',Buffer.from(d,'base64'));await b.close();srv.close();return}
  let next=0,errs=0;
  const worker=async()=>{const p=await mk();
    while(true){const i=next++;if(i>=tl.length)break;if(process.env.K3D_ONLY&&!process.env.K3D_ONLY.split(',').includes(String(i)))continue;const s=tl[i];const n=Math.round(s.dur*FPS);const tmp=`${outd}/s${String(i).padStart(2,'0')}.tmp.mp4`;
      const ff=cp.spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',String(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','30','-r',String(FPS),tmp],{stdio:['pipe','inherit','inherit']});
      await p.evaluate(([n,pr])=>window.loadScene(n,pr),[s.js,s.params]);const t0=Date.now();
      for(let k=0;k<n;k+=STEP){const d=await p.evaluate(([t,du,c,l])=>window.drawFrame(t,du,c,l),[k/FPS,s.dur,s.cues,s.lens]);const buf=Buffer.from(d,'base64');
        for(let j=0;j<STEP&&k+j<n;j++)if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
      ff.stdin.end();await new Promise(r=>ff.on('close',r));fs.renameSync(tmp,`${outd}/s${String(i).padStart(2,'0')}.mp4`);
      console.log(`sahne ${i} (${s.js}) ${n} kare ${((Date.now()-t0)/1000).toFixed(0)} sn`)}};
  await Promise.all(Array.from({length:+par},worker));await b.close();srv.close()})().catch(e=>{console.error('HATA',e);process.exit(1)});
