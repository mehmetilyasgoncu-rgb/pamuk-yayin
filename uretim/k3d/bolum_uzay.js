// 3D bolum: Uzaya Yolculuk (Pamuk + Tospik). Roket, geri sayim, yildiz sayma, Ay, Gunes, gezegenler, buyuk/kucuk quiz, tekerleme, eve donus, uyku.
import {THREE,M,mesh,SPH,RoundedBoxGeometry,makePamuk,makeTospik,makeStar,makeTree,makeFlower,T,RT,RR,FONT,RAINBOW,mouthAmt,camKeys,pop,bounce,sstep,clamp,lerp} from './motor.js';

const C=h=>new THREE.Color(h);
const mix=(a,b,k)=>'#'+C(a).lerp(C(b),clamp(k)).getHexString();
const nm=(g,m,p=[0,0,0],s=[1,1,1],par=null)=>{const o=mesh(g,m,p,s,par);o.castShadow=false;o.receiveShadow=false;return o};
const scr=(w,v)=>{w.cam.updateMatrixWorld(true);const p=v.clone().project(w.cam);return[(p.x*.5+.5)*w.W,(-p.y*.5+.5)*w.H]};
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
function rngOf(seed){let r=seed*9301+49297;return()=>((r=(r*9301+49297)%233280)/233280)}

// ---------------- parilti / gok ----------------
const _gt={};
function glowTex(c0,c1){const k=c0+c1;if(_gt[k])return _gt[k];const cv=document.createElement('canvas');cv.width=cv.height=128;const g=cv.getContext('2d'),rg=g.createRadialGradient(64,64,0,64,64,64);rg.addColorStop(0,c0);rg.addColorStop(1,c1);g.fillStyle=rg;g.fillRect(0,0,128,128);return _gt[k]=new THREE.CanvasTexture(cv)}
function glow(c0,c1,size,par,add=false){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex(c0,c1),fog:false,depthWrite:false,transparent:true,blending:add?THREE.AdditiveBlending:THREE.NormalBlending}));s.scale.set(size,size,1);if(par)par.add(s);return s}

function skyInit(w,top,bot){const cv=document.createElement('canvas');cv.width=4;cv.height=256;const g=cv.getContext('2d');const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;w.scene.background=tx;w.o.skyG=g;w.o.skyTex=tx;paintSky(w,top,bot)}
function paintSky(w,top,bot){const g=w.o.skyG,gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,top);gr.addColorStop(1,bot);g.fillStyle=gr;g.fillRect(0,0,4,256);w.o.skyTex.needsUpdate=true}

function starField(w,{n=420,seed=3,op=1}={}){const rnd=rngOf(seed),pos=new Float32Array(n*3),col=new Float32Array(n*3),cc=['#ffffff','#fff4c9','#cfe3ff','#ffd6f0'];
 for(let i=0;i<n;i++){pos[i*3]=(rnd()-.5)*190;pos[i*3+1]=(rnd()-.5)*110+8;pos[i*3+2]=-95+rnd()*60;const c=C(cc[i%4]);col[i*3]=c.r;col[i*3+1]=c.g;col[i*3+2]=c.b}
 const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.BufferAttribute(pos,3));geo.setAttribute('color',new THREE.BufferAttribute(col,3));
 const p=new THREE.Points(geo,new THREE.PointsMaterial({size:3.2,sizeAttenuation:false,vertexColors:true,transparent:true,opacity:op,fog:false,depthWrite:false}));w.scene.add(p);return p}

function lightRig(w,{sun='#fff6e0',si=2.3,pos=[8,10,12],hs='#8a9bff',hg='#2b1b5e',hi=.9,env=.35,shadow=false,sh=14}={}){
 const S=w.scene,d=new THREE.DirectionalLight(sun,si);d.position.set(...pos);
 if(shadow){d.castShadow=true;d.shadow.mapSize.set(1024,1024);Object.assign(d.shadow.camera,{left:-sh,right:sh,top:sh,bottom:-sh,near:1,far:70});d.shadow.camera.updateProjectionMatrix();d.shadow.radius=4;d.shadow.bias=-.0004;d.shadow.normalBias=.02}
 S.add(d);const h=new THREE.HemisphereLight(hs,hg,hi);S.add(h);S.environment=w.envTex;S.environmentIntensity=env;w.o.sun=d;w.o.hemi=h}

function spaceStage(w,{seed=1,neb=[['122,60,255',-30,14],['255,79,160',40,4],['46,197,255',6,32]],top='#03041a',bot='#1a0f4a',...lr}={}){
 const o=w.o,S=w.scene;skyInit(w,top,bot);o.stars=starField(w,{seed});
 neb.forEach(([c,x,y],i)=>{glow(`rgba(${c},.32)`,`rgba(${c},0)`,[80,70,90][i%3],S,true).position.set(x,y,-78-i*3)});
 o.tw=[];const rnd=rngOf(seed+7);
 for(let i=0;i<26;i++){const s=glow('rgba(255,255,255,1)','rgba(255,255,255,0)',1.2,S,true);s.position.set((rnd()-.5)*70,-6+rnd()*34,-45-rnd()*20);s.userData={sz:.9+rnd()*1.1,ph:rnd()*9,sp:1+rnd()*2.5};o.tw.push(s)}
 lightRig(w,lr)}
function spaceTick(w,t,drift=.12){const o=w.o;o.stars.position.x=-t*drift;o.tw.forEach(s=>{const u=s.userData;s.scale.setScalar(u.sz*(.55+.45*Math.sin(t*u.sp+u.ph)))})}

// ---------------- cimen ----------------
function ground(w,{col='#5ab04f',hills=['#4d9f48','#47963f','#52a64b','#4a9a44','#4d9f48'],trees=true,flowers=10,seed=1}={}){
 const S=w.scene,rnd=rngOf(seed);const gm=new THREE.MeshStandardMaterial({color:col,roughness:.95});const gr=mesh(new THREE.CircleGeometry(80,64),gm);gr.rotation.x=-Math.PI/2;gr.castShadow=false;S.add(gr);
 [[-22,-26,12],[14,-32,16],[34,-18,11],[-4,-40,18],[-40,-12,13]].forEach(([x,z,s],i)=>{const h=mesh(SPH,new THREE.MeshStandardMaterial({color:hills[i],roughness:.95}),[x,-s*.55,z],[s*1.4,s,s*1.2],S);h.castShadow=false});
 if(trees)for(const [x,z,s] of [[-13,-9,1.6],[-8,-14,1.3],[11,-10,1.8],[17,-5,1.3],[-18,-4,1.5],[6,-16,1.4]]){const tr=makeTree(s);tr.position.set(x,0,z);S.add(tr)}
 for(let i=0;i<flowers;i++){const f=makeFlower(['#ff7ab0','#ffd23f','#ffffff','#b58cff','#ff8a5c'][i%5],1+rnd()*.5);f.position.set((rnd()-.5)*36,0,-2-rnd()*10+(i%3==0?7:0));f.rotation.y=rnd()*6;S.add(f)}
 return gm}

// ---------------- roket ----------------
function makeRocket(){const g=new THREE.Group(),WH=M('#ffffff',.3,0,{clearcoat:1,clearcoatRoughness:.15}),RD=M('#ff3b57',.3,0,{clearcoat:1,clearcoatRoughness:.15});
 mesh(new THREE.CylinderGeometry(.9,1.05,3.4,28),WH,[0,2.2,0],[1,1,1],g);
 mesh(new THREE.ConeGeometry(.9,1.7,28),RD,[0,4.75,0],[1,1,1],g);
 mesh(new THREE.CylinderGeometry(.98,1.02,.34,28),M('#2e9bff',.35),[0,1.2,0],[1,1,1],g);
 mesh(new THREE.CylinderGeometry(.95,.99,.2,28),M('#ffd23f',.35),[0,3.5,0],[1,1,1],g);
 const win=mesh(SPH,M('#8fdcff',.08,0,{clearcoat:1,emissive:'#3aa8ff',emissiveIntensity:.35}),[0,2.45,.84],[.46,.46,.22],g);
 const wr=mesh(new THREE.TorusGeometry(.47,.09,10,28),M('#d5dbe8',.35,.5),[0,2.45,.9],[1,1,1],g);
 for(const a of[Math.PI*.5,Math.PI*.5+Math.PI*2/3,Math.PI*.5+Math.PI*4/3]){const f=mesh(SPH,RD,[Math.cos(a)*1.12,.95,Math.sin(a)*1.12],[.62,.95,.14],g);f.rotation.y=-a+Math.PI/2}
 mesh(new THREE.CylinderGeometry(.55,.72,.5,22),M('#59607a',.4,.6),[0,.5,0],[1,1,1],g);
 const fl=new THREE.Group();fl.position.set(0,.3,0);g.add(fl);
 const o1=nm(new THREE.ConeGeometry(.62,2.3,18),new THREE.MeshBasicMaterial({color:'#ff8a1f',transparent:true,opacity:.9,fog:false}),[0,-1.1,0],[1,1,1],fl);o1.rotation.x=Math.PI;
 const o2=nm(new THREE.ConeGeometry(.34,1.5,18),new THREE.MeshBasicMaterial({color:'#fff2a0',fog:false}),[0,-.72,0],[1,1,1],fl);o2.rotation.x=Math.PI;
 const gl=glow('rgba(255,170,60,.9)','rgba(255,170,60,0)',5,fl,true);gl.position.y=-1.2;
 fl.visible=false;g.userData={fl,gl};return g}
function rocketAt(w,x,y,z,s=1,ry=0){const R=makeRocket();R.position.set(x,y,z);R.scale.setScalar(s);R.rotation.y=ry;w.scene.add(R);return R}
function flame(R,t,on,sz=1){const fl=R.userData.fl;fl.visible=on>.02;if(on>.02){const f=1+.18*Math.sin(t*32)+.1*Math.sin(t*51);fl.scale.set(.9+.1*Math.sin(t*40),on*sz*f,.9+.1*Math.sin(t*37))}}

// ---------------- gezegenler ----------------
const _tx={};
function planetTex(kind){if(_tx[kind])return _tx[kind];const cv=document.createElement('canvas');cv.width=512;cv.height=256;const g=cv.getContext('2d');const rnd=rngOf(kind.length*97+kind.charCodeAt(0));
 const blob=(x,y,rx,ry,col,a=1)=>{const rot=rnd()*3;for(const dx of[-512,0,512]){g.save();g.globalAlpha=a;g.fillStyle=col;g.beginPath();g.ellipse(x+dx,y,rx,ry,rot,0,7);g.fill();g.restore()}};
 const waves=(n,cols,wmin,wmax,amp)=>{for(let k=0;k<n;k++){g.strokeStyle=cols[k%cols.length];g.lineWidth=wmin+rnd()*(wmax-wmin);g.beginPath();const y0=rnd()*256,a=2+rnd()*amp,f=2+Math.floor(rnd()*3);for(let x=0;x<=512;x+=8){const y=y0+Math.sin(x/512*Math.PI*2*f+k)*a;x?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}};
 if(kind==='earth'){g.fillStyle='#2b86ff';g.fillRect(0,0,512,256);
  for(let i=0;i<13;i++){const x=rnd()*512,y=55+rnd()*146;blob(x,y,28+rnd()*38,14+rnd()*22,'#44bf4f');blob(x+5,y+3,16+rnd()*22,8+rnd()*12,'#7bdc5a',.9)}
  for(let i=0;i<16;i++)blob(rnd()*512,20+rnd()*216,30+rnd()*46,6+rnd()*8,'#ffffff',.55);blob(256,4,320,16,'#ffffff',.9);blob(256,254,320,16,'#ffffff',.9)}
 else if(kind==='mars'){g.fillStyle='#dd5b3c';g.fillRect(0,0,512,256);
  for(let i=0;i<14;i++)blob(rnd()*512,30+rnd()*196,26+rnd()*40,10+rnd()*18,'#a8321f',.55);
  for(let i=0;i<10;i++)blob(rnd()*512,30+rnd()*196,20+rnd()*30,8+rnd()*12,'#f4a070',.6);blob(256,2,300,14,'#ffffff',.9);blob(256,256,300,12,'#ffffff',.85)}
 else if(kind==='jupiter'){const b=['#f6e3b8','#e8a35a','#fbf0d0','#cf7a3c','#f3d49a','#b9632f','#f6e3b8'];for(let i=0;i<14;i++){g.fillStyle=b[i%b.length];g.fillRect(0,i*18.3,512,19)}
  waves(26,['rgba(255,255,255,.2)','rgba(120,50,20,.16)'],6,12,5);blob(150,160,34,19,'#d9472b');blob(150,160,20,10,'#f4825e')}
 else if(kind==='saturn'){const b=['#f3e2a6','#e9cb7f','#f6ecc4','#dcb867','#f3e2a6'];for(let i=0;i<12;i++){g.fillStyle=b[i%b.length];g.fillRect(0,i*21.4,512,22)}
  waves(18,['rgba(255,255,255,.22)','rgba(150,100,30,.12)'],5,10,4)}
 else{g.fillStyle='#c7cad6';g.fillRect(0,0,512,256);for(let i=0;i<22;i++){const x=rnd()*512,y=20+rnd()*216,r=8+rnd()*26;for(const dx of[-512,0,512]){g.fillStyle='rgba(140,146,166,.8)';g.beginPath();g.arc(x+dx,y,r,0,7);g.fill();g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=3;g.beginPath();g.arc(x+dx-1,y-1,r,0,7);g.stroke()}}}
 const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.wrapS=THREE.RepeatWrapping;return _tx[kind]=tx}
function makePlanet(kind,r,{face=true,ring=false}={}){const g=new THREE.Group();
 const body=new THREE.Mesh(new THREE.SphereGeometry(1,48,32),new THREE.MeshStandardMaterial({map:planetTex(kind),roughness:.75}));body.scale.setScalar(r);g.add(body);
 const blk=new THREE.MeshBasicMaterial({color:'#2a1730'}),wh=new THREE.MeshBasicMaterial({color:'#ffffff'}),pk=new THREE.MeshBasicMaterial({color:'#ff8fa8'});
 if(face){for(const s of[-1,1]){nm(SPH,blk,[s*.3*r,.16*r,.935*r],[.1*r,.14*r,.05*r],g);nm(SPH,wh,[s*.3*r-.025*r,.22*r,.975*r],[.035*r,.04*r,.02*r],g);nm(SPH,pk,[s*.52*r,-.06*r,.84*r],[.13*r,.085*r,.05*r],g)}
  const sm=nm(new THREE.TorusGeometry(.16*r,.028*r,8,20,Math.PI),blk,[0,-.1*r,.975*r],[1,1,1],g);sm.rotation.z=Math.PI}
 if(ring){const rg=new THREE.Group(),mk=(a,b,c,op)=>{const m=new THREE.Mesh(new THREE.RingGeometry(a*r,b*r,72),new THREE.MeshStandardMaterial({color:c,roughness:.8,side:THREE.DoubleSide,transparent:true,opacity:op}));m.rotation.x=-Math.PI/2;rg.add(m)};
  mk(1.3,1.62,'#efd48e',.95);mk(1.7,2.15,'#cfae6e',.92);rg.rotation.x=.42;rg.rotation.z=-.22;g.add(rg)}
 g.userData={body,r};return g}

// ---------------- gunes / ay (yuzlu) ----------------
function makeSun(){const g=new THREE.Group(),core=new THREE.MeshBasicMaterial({color:'#ffd93b',fog:false}),ray=new THREE.MeshBasicMaterial({color:'#ffb52e',fog:false});
 glow('rgba(255,236,140,.75)','rgba(255,236,140,0)',15,g).position.z=-1.5;
 const rays=new THREE.Group();g.add(rays);
 for(let i=0;i<12;i++){const a=i/12*Math.PI*2,c=nm(new THREE.ConeGeometry(.42,1.2,12),ray,[Math.cos(a)*2.95,Math.sin(a)*2.95,0],[1,1,1],rays);c.rotation.z=a-Math.PI/2}
 nm(SPH,core,[0,0,0],[2.3,2.3,2.3],g);
 const blk=new THREE.MeshBasicMaterial({color:'#6b3000',fog:false}),wh=new THREE.MeshBasicMaterial({color:'#ffffff',fog:false}),pk=new THREE.MeshBasicMaterial({color:'#ff9a7a',fog:false});
 for(const s of[-1,1]){nm(SPH,blk,[s*.8,.45,2.15],[.2,.3,.1],g);nm(SPH,wh,[s*.8-.04,.55,2.24],[.07,.08,.04],g);nm(SPH,pk,[s*1.35,-.3,1.85],[.34,.22,.1],g)}
 const sm=nm(new THREE.TorusGeometry(.55,.075,8,24,Math.PI),blk,[0,-.15,2.2],[1,1,1],g);sm.rotation.z=Math.PI;
 g.userData.rays=rays;return g}
function makeMoon(){const g=new THREE.Group();glow('rgba(255,244,190,.8)','rgba(255,244,190,0)',16,g).position.z=-1.5;
 const sh=new THREE.Shape(),th=Math.atan2(.7924,.61),ph=Math.atan2(.7924,.11);
 sh.absarc(0,0,1,th,2*Math.PI-th,false);sh.absarc(.5,0,.8,2*Math.PI-ph,ph,true);
 const geo=new THREE.ExtrudeGeometry(sh,{depth:.3,bevelEnabled:true,bevelThickness:.08,bevelSize:.06,bevelSegments:3,curveSegments:40});geo.center();
 const body=new THREE.Group();body.rotation.z=-.3;g.add(body);
 nm(geo,M('#ffeaa0',.5,0,{emissive:'#ffe27a',emissiveIntensity:.9,fog:false}),[0,0,0],[2.4,2.4,2.4],body);
 const dk=new THREE.MeshBasicMaterial({color:'#8a6200',fog:false}),pk=new THREE.MeshBasicMaterial({color:'#ff9db0',fog:false});
 const eye=nm(new THREE.TorusGeometry(.1,.026,8,16,Math.PI),dk,[-.62,.22,.3],[1,1,1],body);eye.rotation.z=Math.PI;eye.scale.setScalar(2.4);eye.position.multiplyScalar(2.4);
 nm(SPH,pk,[-.74*2.4,-.08*2.4,.28*2.4],[.15*2.4,.1*2.4,.04*2.4],body);
 const sm=nm(new THREE.TorusGeometry(.09,.022,8,16,Math.PI),dk,[-.6*2.4,-.2*2.4,.3*2.4],[1,1,1],body);sm.rotation.z=Math.PI;sm.scale.setScalar(2.4);
 return g}

// ---------------- karakterler ----------------
function hideBlob(root){root.traverse(o=>{if(o.material&&o.material.transparent&&o.material.type==='MeshBasicMaterial')o.visible=false})}
function astro(w,x,y,z,s=1.1,ry=0,{blob=false,shades=false}={}){const P=makePamuk({shirt:'#ff8a3d'});if(!blob)hideBlob(P.root);P.root.position.set(x,y,z);P.root.scale.setScalar(s);P.root.rotation.y=ry;
 const gm=new THREE.MeshPhysicalMaterial({color:'#bfe6ff',transparent:true,opacity:.2,roughness:.04,metalness:0,clearcoat:1,clearcoatRoughness:.05,depthWrite:false});
 nm(SPH,gm,[0,0,.04],[1.3,1.18,1.2],P.head).renderOrder=5;
 nm(SPH,new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.5,depthWrite:false}),[-.55,.66,.98],[.2,.1,.04],P.head).renderOrder=6;
 const ring=nm(new THREE.TorusGeometry(1.0,.14,10,32),M('#dfe4f0',.35,.4),[0,1.62,0],[1,.92,.9],P.root);ring.rotation.x=Math.PI/2;
 nm(new RoundedBoxGeometry(1.0,1.2,.5,3,.12),M('#dfe4f0',.5,.3),[0,1.55,-.86],[1,1,1],P.root);
 nm(SPH,M('#2e9bff',.4),[0,1.25,.82],[.2,.2,.08],P.root);nm(SPH,M('#ff3b57',.4),[.28,1.0,.84],[.12,.12,.06],P.root);
 if(shades){const dk=M('#15152a',.1,0,{clearcoat:1});P.shades=new THREE.Group();P.head.add(P.shades);for(const s2 of[-1,1])nm(SPH,dk,[s2*.36,.1,.9],[.27,.21,.1],P.shades);nm(new THREE.BoxGeometry(.3,.05,.04),dk,[0,.12,.92],[1,1,1],P.shades);P.shades.visible=true}
 w.scene.add(P.root);return P}
function astroT(w,x,y,z,s=1.2,ry=0,{blob=false}={}){const K=makeTospik();if(!blob)hideBlob(K.root);K.root.position.set(x,y,z);K.root.scale.setScalar(s);K.root.rotation.y=ry;
 const gm=new THREE.MeshPhysicalMaterial({color:'#bfe6ff',transparent:true,opacity:.2,roughness:.04,metalness:0,clearcoat:1,clearcoatRoughness:.05,depthWrite:false});
 nm(SPH,gm,[0,.14,.1],[1.0,.92,.95],K.head).renderOrder=5;
 nm(SPH,new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.5,depthWrite:false}),[-.38,.5,.72],[.14,.07,.03],K.head).renderOrder=6;
 w.scene.add(K.root);return K}
const floatY=(t,ph,a=.25)=>Math.sin(t*1.1+ph)*a;
function drift(P,t,ph,k=1){P.root.rotation.z=Math.sin(t*.8+ph)*.07*k;P.root.rotation.x=Math.sin(t*.6+ph*2)*.05*k}

// ---------------- 2D bindirme ----------------
function tag(g,txt,x,y,col,k=1,num=null,fs=46){if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.font=FONT.replace('{S}',fs);const tw=g.measureText(txt).width,pw=tw+70+(num!=null?fs*1.7:0);
 RR(g,0,0,pw,fs*1.9,fs*.95,'rgba(255,255,255,.95)',col,8);let tx=0;
 if(num!=null){g.beginPath();g.arc(-pw/2+fs*.95+8,0,fs*.72,0,7);g.fillStyle=col;g.fill();T(g,String(num),-pw/2+fs*.95+8,3,fs*.95,'#fff','rgba(0,0,0,.2)',5);tx=fs*.85}
 T(g,txt,tx,3,fs,col,'#fff',0);g.restore()}
function badge(g,x,y,n,k,col='#ffb300',r=40){if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=col;g.fill();g.lineWidth=8;g.strokeStyle='#fff';g.stroke();T(g,String(n),0,5,r*1.35,'#fff','rgba(0,0,0,.25)',8);g.restore()}
function star2(g,x,y,r,col='#ffd23f'){g.save();g.translate(x,y);g.beginPath();for(let i=0;i<10;i++){const rr=i%2?r*.45:r,a=i/10*Math.PI*2-Math.PI/2;i?g.lineTo(Math.cos(a)*rr,Math.sin(a)*rr):g.moveTo(Math.cos(a)*rr,Math.sin(a)*rr)}g.closePath();g.fillStyle=col;g.fill();g.lineWidth=r*.12;g.strokeStyle='#fff';g.lineJoin='round';g.stroke();g.restore()}
function banner(g,w,txt,k,y=70,fs=44){if(k<.02)return;g.save();g.translate(w.W/2,y);g.scale(k,k);g.font=FONT.replace('{S}',fs);const tw=g.measureText(txt).width+90;RR(g,0,0,tw,fs*2,fs,'rgba(20,16,70,.78)','#9fb2ff',7);T(g,txt,0,4,fs,'#ffffff','#2b2f8a',0);g.restore()}
function qmark(g,x,y,t,k){if(k<.02)return;g.save();g.translate(x,y+Math.sin(t*4)*6);g.scale(k,k);g.beginPath();g.arc(0,0,38,0,7);g.fillStyle='#ffb300';g.fill();g.lineWidth=7;g.strokeStyle='#fff';g.stroke();T(g,'?',0,4,56,'#fff','rgba(0,0,0,.25)',7);g.restore()}

function bar(par,a,b,r,mt){const d=b.clone().sub(a),len=d.length(),m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,len,8),mt);m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());par.add(m);return m}

const PL=[['earth','DÜNYA','#1f74e0',1.35],['mars','MARS','#d2452a',.95],['jupiter','JÜPİTER','#d9822b',2.4],['saturn','SATÜRN','#b58a1f',1.85]];

// ================= SAHNELER =================
export const scenes={
 // ---- s0: giris (aksam, firlatma alani)
 s0:{fade:'#1d1650',build(w){const o=w.o;skyInit(w,'#3a2f8c','#ffb98a');w.scene.fog=new THREE.Fog('#ffb98a',32,90);o.stars=starField(w,{seed:4,op:.35});
   lightRig(w,{sun:'#ffc58a',si:1.9,pos:[-9,6,12],hs:'#a89cff',hg:'#6a7a4a',hi:.85,env:.3,shadow:true});ground(w,{seed:3});
   const pad=mesh(new THREE.CylinderGeometry(2.7,2.9,.28,40),M('#8a8fa3',.6,.2),[3.4,.14,-2.4],[1,1,1],w.scene);pad.castShadow=false;
   o.R=rocketAt(w,3.4,.28,-2.4,1.15,.3);o.P=astro(w,-3.4,0,1.6,1.25,.3,{blob:true});o.K=astroT(w,17,0,2,1.25,-1.5,{blob:true})},
  frame(w,t,dur,cu,ln){const o=w.o;o.P.pose({t,wave:sstep(.3,.8,t),mouth:mouthAmt(t,cu,ln),look:.12*Math.sin(t),hop:bounce(t,cu[1],.4,.35)});
   o.K.root.position.x=lerp(15,6.4,sstep(0,2.8,t));o.K.root.rotation.y=lerp(-1.55,-.7,sstep(2.5,3.3,t));o.K.pose({t,walk:t<2.9?1:0,look:.1});
   o.R.rotation.y=.3+Math.sin(t*.4)*.05;
   camKeys(w,t,[{t:0,p:[0,4.6,20],l:[0,3.6,0],f:36},{t:dur,p:[0,4.4,17.5],l:[0,3.6,0],f:36}]);
   const k=pop(t,.2,.7);w.g.save();w.g.translate(w.W/2,96);w.g.scale(k,k);RT(w.g,'Uzaya Yolculuk',0,0,102,RAINBOW,16);w.g.restore();
   tag(w.g,'Roketle uzaya gidiyoruz!',w.W/2,w.H-62,'#6a3fc8',pop(t,1.2,.6),null,44)}},

 // ---- s1: geri sayim ve kalkis
 s1:{fade:'#1d1650',build(w){const o=w.o;skyInit(w,'#3a2f8c','#ffb98a');w.scene.fog=new THREE.Fog('#ffb98a',32,90);o.stars=starField(w,{seed:5,op:.35});
   lightRig(w,{sun:'#ffc58a',si:1.9,pos:[-9,6,12],hs:'#a89cff',hg:'#6a7a4a',hi:.85,env:.3,shadow:true});ground(w,{seed:7});
   const pad=mesh(new THREE.CylinderGeometry(2.7,2.9,.28,40),M('#8a8fa3',.6,.2),[0,.14,-3],[1,1,1],w.scene);pad.castShadow=false;
   o.R=rocketAt(w,0,.28,-3,1.2,0);o.P=astro(w,-6.8,0,1.4,1.25,.55,{blob:true});o.K=astroT(w,6.6,0,1.6,1.25,-.6,{blob:true});
   o.puffs=[];for(let i=0;i<18;i++){const m=new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,fog:false,depthWrite:false});const p=nm(SPH,m,[0,0,0],[.1,.1,.1],w.scene);p.userData={a:i/18*Math.PI*2+i*.4,sp:.9+(i%5)*.25,d:i*.07};o.puffs.push(p)}},
  frame(w,t,dur,cu,ln){const o=w.o,tl=cu[11],ti=cu[10]+.15,up=Math.max(0,t-tl);
   const k=sstep(tl,tl+3.2,t);paintSky(w,mix('#3a2f8c','#05072a',k),mix('#ffb98a','#2a2a78',k));w.scene.fog.color.set(mix('#ffb98a','#2a2a78',k));o.stars.material.opacity=.35+.65*k;
   // geri sayim
   let hop=0;for(let i=1;i<=11;i++)hop=Math.max(hop,bounce(t,cu[i],.3,.3));
   const cheer=sstep(tl,tl+.35,t);
   o.P.pose({t,hop,up:cheer,mouth:mouthAmt(t,cu,ln),look:.2});o.K.pose({t,hop:hop*.8,look:-.2,mouth:t>tl&&t<tl+1.2?.7:0});
   const shake=t>cu[7]&&t<tl?clamp((t-cu[7])/(tl-cu[7]))*.07:0;
   const liftY=.5*5.2*up*up;o.R.position.set(Math.sin(t*61)*shake,.28+liftY,-3);o.R.rotation.z=Math.sin(t*47)*shake*.5;
   flame(o.R,t,t>=tl?1:(t>ti?.35+.2*Math.sin(t*30):0),t>=tl?1.15:1);
   o.puffs.forEach(p=>{const u=p.userData,a=(t-ti-u.d);if(a<0){p.material.opacity=0;return}const e=clamp(a/3.2);p.material.opacity=.8*(1-e)*(a<.3?a/.3:1);const r=.7+e*5.2*u.sp;p.position.set(Math.cos(u.a)*r,.5+e*1.3+Math.max(0,Math.sin(u.a))*.2,-3+Math.sin(u.a)*r*.6);p.scale.setScalar(.5+e*1.9)});
   camKeys(w,t,[{t:0,p:[0,4.6,20],l:[0,4.6,0],f:36},{t:tl,p:[0,4.6,20],l:[0,4.6,0],f:36},{t:tl+3.2,p:[0,8,21],l:[0,14,0],f:38}]);
   // 2D
   tag(w.g,'GERİ SAYIM',215,76,'#e0552b',pop(t,.3,.5),null,40);
   for(let i=1;i<=10;i++){const t0=cu[i],t1=i<10?cu[i+1]:tl;if(t>=t0&&t<t1){const n=11-i;const kk=pop(t,t0,.38);w.g.save();w.g.translate(w.W/2,178);w.g.scale(kk,kk);w.g.beginPath();w.g.arc(0,0,114,0,7);w.g.fillStyle=RAINBOW[n%6];w.g.fill();w.g.lineWidth=14;w.g.strokeStyle='#fff';w.g.stroke();T(w.g,String(n),0,8,n>9?138:172,'#fff','rgba(0,0,0,.28)',12);w.g.restore()}}
   if(t>=tl){const kk=pop(t,tl,.5);w.g.save();w.g.translate(330,200);w.g.scale(kk,kk);RT(w.g,'KALKIŞ!',0,0,118,RAINBOW,18);w.g.restore()}}},

 // ---- s2: uzayda yildiz sayma (Buyuk Ayi, 7 yildiz)
 s2:{fade:'#05041e',build(w){const o=w.o;spaceStage(w,{seed:6});
   o.P=astro(w,-7.9,-1.8,1,.95,.4);o.K=astroT(w,7.0,-1.5,1.5,1.0,-.5);o.R=rocketAt(w,0,-3.4,-5,.5,.35);o.R.rotation.z=.12;
   const pts=[[-9.4,4.2],[-6.8,5.2],[-4.2,5.7],[-1.6,6.5],[2.4,7.7],[3.3,4.4],[-.7,3.7]];o.sp=pts;o.bs=[];o.bars=[];
   const bm=new THREE.MeshBasicMaterial({color:'#ffe27a',transparent:true,opacity:.55,fog:false});
   pts.forEach(([x,y],i)=>{const s=makeStar('#ffd23f',1.05);s.position.set(x,y,-2);s.castShadow=false;glow('rgba(255,230,120,.8)','rgba(255,230,120,0)',4.8,s,true);w.scene.add(s);o.bs.push(s)});
   const ed=[[0,1],[1,2],[2,3],[3,4],[4,5],[5,6],[6,3]];ed.forEach(([a,b])=>{const m=bar(w.scene,V(pts[a][0],pts[a][1],-2),V(pts[b][0],pts[b][1],-2),.05,bm);m.visible=false;o.bars.push([m,b===3&&a===6?8:b])})},
  frame(w,t,dur,cu,ln){const o=w.o;spaceTick(w,t,.2);
   const times=[2,3,4,5,6,7,8].map(i=>cu[i]);let hop=0;for(const c of times)hop=Math.max(hop,bounce(t,c,.35,.35));
   o.P.pose({t,hop:floatY(t,0)-1.8+hop,mouth:mouthAmt(t,cu,ln),armA:[.5,t>cu[1]?2.3+Math.sin(t*2.5)*.06:.6],look:.25,wave:0});drift(o.P,t,0);
   o.K.pose({t,hop:floatY(t,2)-1.5,look:-.3,mouth:0});drift(o.K,t,2);
   o.R.position.y=-3.4+Math.sin(t*.9)*.18;flame(o.R,t,1,1);
   camKeys(w,t,[{t:0,p:[0,4.6,22],l:[0,3.6,0],f:38},{t:dur,p:[.4,4.8,20],l:[0,3.9,0],f:38}]);
   o.bs.forEach((s,i)=>{const k=pop(t,times[i]-.05,.55);s.visible=k>.02;const fin=cu[9],bn=t>fin?bounce(t,fin,.8,.18):0;s.scale.setScalar(Math.max(.001,k)*(1+bn));s.position.y=o.sp[i][1]+Math.sin(t*1.6+i)*.12;s.rotation.y=Math.sin(t*1.2+i)*.4;s.rotation.z=Math.sin(t*1.1+i*2)*.12});
   o.bars.forEach(([m,idx])=>{m.visible=idx===8?t>=cu[9]:t>=times[idx]+.15});
   o.bs.forEach((s,i)=>{if(t>=times[i]){const p=scr(w,V(o.sp[i][0],o.sp[i][1]-1.45,-2));badge(w.g,p[0],p[1],i+1,pop(t,times[i]+.05,.4))}});
   if(t>=cu[9])tag(w.g,'7 YILDIZ',w.W/2,w.H-58,'#d98300',pop(t,cu[9],.5),null,54);
   tag(w.g,'UZAY',160,76,'#5b3fa8',pop(t,.3,.5),null,40)}},

 // ---- s3: Ay yuzeyi, yercekimi az, hop hop
 s3:{fade:'#05041e',build(w){const o=w.o;spaceStage(w,{seed:8,pos:[9,12,9],shadow:true,sh:16,si:2.5,hi:.7});
   const gm=new THREE.MeshStandardMaterial({color:'#b9bccb',roughness:1});const gr=mesh(new THREE.CircleGeometry(70,64),gm);gr.rotation.x=-Math.PI/2;gr.castShadow=false;w.scene.add(gr);
   const rnd=rngOf(11);o.cr=[];
   [[-9,-5,2.4],[6,-8,3.2],[-3,-12,2.8],[10,-2,1.6],[-13,1,1.8],[1,-4.5,1.7],[15,-14,3.6],[-18,-10,3.2]].forEach(([x,z,r],i)=>{const dk=nm(new THREE.CircleGeometry(r,36),new THREE.MeshStandardMaterial({color:'#8d91a6',roughness:1}),[x,.03,z],[1,1,1],w.scene);dk.rotation.x=-Math.PI/2;
     const rim=mesh(new THREE.TorusGeometry(r,.2+r*.05,8,40),new THREE.MeshStandardMaterial({color:'#d3d6e2',roughness:1}),[x,.05,z],[1,1,.45],w.scene);rim.rotation.x=Math.PI/2;rim.castShadow=false;o.cr.push([x,z,r])});
   for(let i=0;i<9;i++){mesh(SPH,new THREE.MeshStandardMaterial({color:'#9a9eb2',roughness:1}),[(rnd()-.5)*26,.18,-2-rnd()*12],[.4+rnd()*.5,.28+rnd()*.2,.4+rnd()*.4],w.scene)}
   o.E=makePlanet('earth',4,{});o.E.position.set(-11,10.5,-34);w.scene.add(o.E);glow('rgba(120,190,255,.55)','rgba(120,190,255,0)',16,o.E,true).position.z=-1;
   o.R=rocketAt(w,8.4,0,-4,.95,-.7);o.R.rotation.z=.07;
   o.P=astro(w,-2.3,0,3,1.2,.3,{blob:true});o.K=astroT(w,4.1,0,3.6,1.15,-.55,{blob:true})},
  frame(w,t,dur,cu,ln){const o=w.o;spaceTick(w,t,.02);o.E.userData.body.rotation.y=t*.12;
   const j=Math.max(0,t-cu[3]),jp=j>0?(j/.95)%1:0,jump=j>0?Math.sin(jp*Math.PI)*4.2*(j<2.9?1:.6):(t>cu[2]+1.2?Math.abs(Math.sin(t*2.2))*.0:0);
   const hop2=t>cu[4]?(Math.sin(((t-cu[4])/1.15%1)*Math.PI)*1.6):0;
   o.P.pose({t,hop:t>=cu[3]?(j<2.9?jump:hop2):0,squash:t>=cu[3]&&jp<.08?.8:0,up:j>0&&j<3?.8:0,wave:t<cu[2]?.9:0,mouth:mouthAmt(t,cu,ln),look:.2});
   o.K.pose({t,walk:t>cu[3]?.5:0,hop:t>=cu[3]?Math.abs(Math.sin(t*3))*.5:0,look:-.3});
   flame(o.R,t,0);
   const cam1=[{t:0,p:[0,3.6,21],l:[0,3.2,0],f:36},{t:cu[2],p:[0,3.6,21],l:[0,3.2,0],f:36},{t:cu[3]+.2,p:[0,5.6,23],l:[0,5.2,0],f:38},{t:dur,p:[0,4.2,21],l:[0,4.2,0],f:36}];camKeys(w,t,cam1);
   tag(w.g,'AY',110,76,'#6a6f8e',pop(t,.3,.5),null,42);
   if(t>=cu[1]&&t<cu[2]-.1){const c=o.cr[5],p=scr(w,V(c[0],.1,c[1])),k=pop(t,cu[1]+.2,.5),pr=70+10*Math.sin(t*5);w.g.save();w.g.globalAlpha=Math.min(1,k);w.g.strokeStyle='#ffe27a';w.g.lineWidth=9;w.g.setLineDash([22,14]);w.g.beginPath();w.g.ellipse(p[0],p[1],pr*1.6,pr*.62,0,0,7);w.g.stroke();w.g.restore();tag(w.g,'KRATER',p[0],p[1]+112,'#a05a00',k,null,40)}
   if(t>=cu[3]){const e=o.E,p=scr(w,e.position.clone());tag(w.g,'DÜNYA',p[0]+10,p[1]-108,'#1f74e0',pop(t,cu[4]+.4,.5),null,36)}
   if(t>=cu[3]&&t<cu[4]){const kk=pop(t,cu[3],.4);w.g.save();w.g.translate(w.W/2+190,110);w.g.scale(kk,kk);RT(w.g,'HOP! HOP! HOP!',0,0,76,RAINBOW,13);w.g.restore()}}},

 // ---- s4: Gunes (gunes yildizdir)
 s4:{fade:'#05041e',build(w){const o=w.o;spaceStage(w,{seed:9,neb:[['255,150,60',22,10],['255,79,160',-26,4],['122,60,255',0,30]],pos:[11,4,9],si:2.4,hs:'#ffcf9a',hg:'#3a1a5e',hi:.8});
   o.S=makeSun();o.S.position.set(5.2,4.4,-8);o.S.scale.setScalar(1.7);w.scene.add(o.S);
   o.P=astro(w,-6.8,-1.4,2,1.2,.35,{shades:true});o.K=astroT(w,-2.6,-1.6,3.2,1.2,-.35);
   o.sw=[0,1,2].map(i=>{const m=nm(SPH,new THREE.MeshBasicMaterial({color:'#8fd8ff',transparent:true,opacity:.9}),[0,0,0],[.12,.2,.08],w.scene);m.userData={ph:i*.8};return m})},
  frame(w,t,dur,cu,ln){const o=w.o;spaceTick(w,t,.08);const S=o.S;S.userData.rays.rotation.z=t*.25;
   const near=sstep(cu[2]-.3,cu[2]+1.0,t),away=sstep(cu[2]+.9,cu[2]+2.2,t);
   S.scale.setScalar(1.7*(1+.04*Math.sin(t*1.5)+bounce(t,cu[0],.9,.1)+near*.14));
   const dx=-away*2.4;
   o.P.pose({t,hop:floatY(t,0)-1.4+bounce(t,cu[1],.4,.3),mouth:mouthAmt(t,cu,ln),armA:[.5,t>cu[2]?2.5+Math.sin(t*14)*.35:.6],up:0,look:.35});drift(o.P,t,0);o.P.root.position.x=-6.8+dx;
   o.K.pose({t,hop:floatY(t,2)-1.6,look:-.3,mouth:0});drift(o.K,t,2);o.K.root.position.x=-2.6+dx;
   o.sw.forEach((m,i)=>{const u=m.userData,a=t>cu[2]+.3,k=((t*.9+u.ph)%1);m.visible=a;m.position.set(-6.8+dx+(i-1)*.7+.9,.8+(1-k)*1.8-k*.6,2.9);m.scale.set(.12,.2*(1-k*.4),.08)});
   camKeys(w,t,[{t:0,p:[0,3.4,22],l:[0,3.2,0],f:38},{t:cu[2]+1.2,p:[1.4,3.6,21],l:[1.4,3.4,0],f:37},{t:dur,p:[0,3.4,22],l:[0,3.2,0],f:38}]);
   tag(w.g,'GÜNEŞ',160,76,'#e69500',pop(t,.3,.5),null,42);
   if(t>=cu[1]){const k=pop(t,cu[1]+.2,.5);w.g.save();w.g.translate(w.W/2-60,w.H-66);w.g.scale(k,k);RR(w.g,0,0,860,86,43,'rgba(255,255,255,.94)','#e69500',9);star2(w.g,-380,0,34);T(w.g,'Güneş bir YILDIZDIR',20,5,50,'#c47a00','#fff',0);w.g.restore()}
   if(t>=cu[2])tag(w.g,'ÇOK SICAK!',w.W/2-250,170,'#d9342b',pop(t,cu[2]+.5,.5),null,54)}},

 // ---- s5: gezegenler (saymak, isimler)
 s5:{fade:'#05041e',build(w){const o=w.o;spaceStage(w,{seed:12,pos:[-10,7,12],si:2.2});
   const xs=[-9.2,-4.4,1.2,7.9];o.xs=xs;o.pl=PL.map(([k,n,c,r],i)=>{const p=makePlanet(k,r,{ring:k==='saturn'});p.position.set(xs[i],5.3,0);w.scene.add(p);p.visible=false;return p});
   o.P=astro(w,-7.2,-2.7,3,.74,.4);o.K=astroT(w,7.4,-2.8,3.3,.82,-.4)},
  frame(w,t,dur,cu,ln){const o=w.o;spaceTick(w,t,.1);const idx=[1,2,3,4];let hop=0;idx.forEach(i=>{hop=Math.max(hop,bounce(t,cu[i],.35,.3))});
   o.P.pose({t,hop:floatY(t,0)-2.7+hop,mouth:mouthAmt(t,cu,ln),armA:[.5,2.2+Math.sin(t*2.5)*.05],look:.3});drift(o.P,t,0);o.K.pose({t,hop:floatY(t,2)-2.8,look:-.3});drift(o.K,t,2);
   o.pl.forEach((p,i)=>{const t0=cu[idx[i]],k=pop(t,t0-.1,.7);p.visible=k>.02;const fin=t>cu[5]?bounce(t,cu[5],.8,.1):0;p.scale.setScalar(Math.max(.001,k)*(1+fin));p.position.y=5.3+Math.sin(t*1.2+i*1.5)*.2;p.userData.body.rotation.y=t*.25+i});
   camKeys(w,t,[{t:0,p:[0,3.6,22],l:[0,3.0,0],f:38},{t:dur,p:[0,3.7,20.5],l:[0,3.0,0],f:38}]);
   o.pl.forEach((p,i)=>{const t0=cu[idx[i]];if(t>=t0){const r=PL[i][3],pp=scr(w,V(o.xs[i],1.9,0)),bp=scr(w,V(o.xs[i]-r*.8-(i===3?.9:0),5.3+r*.9+(i===2?.2:0),0));tag(w.g,PL[i][1],pp[0],pp[1],PL[i][2],pop(t,t0+.1,.5),null,36);badge(w.g,bp[0],bp[1],i+1,pop(t,t0+.05,.45),PL[i][2],38)}});
   if(t>=cu[5])tag(w.g,'4 GEZEGEN',w.W/2,w.H-56,'#5b3fa8',pop(t,cu[5],.5),null,48)}},

 // ---- s6: en buyuk / en kucuk quiz
 s6:{fade:'#05041e',build(w){const o=w.o;spaceStage(w,{seed:14,pos:[-8,9,13],si:2.2});
   const order=[0,2,1,3],xs=[-9.2,-3.9,1.3,7.4];o.pl=order.map((pi,j)=>{const [k,n,c,r]=PL[pi];const p=makePlanet(k,r,{ring:k==='saturn'});p.position.set(xs[j],r+.55,0);p.userData.base=r+.55;p.userData.pi=pi;p.userData.x=xs[j];w.scene.add(p);return p});
   mesh(new RoundedBoxGeometry(27,.18,1.6,3,.08),M('#59d7ff',.3,0,{emissive:'#2fb3ff',emissiveIntensity:.6}),[-.4,.1,0],[1,1,1],w.scene).castShadow=false;
   o.hl=nm(new THREE.TorusGeometry(1,.09,12,48),new THREE.MeshBasicMaterial({color:'#ffe27a',transparent:true,opacity:.95,fog:false}),[0,0,0],[1,1,1],w.scene);o.hl.visible=false;
   o.P=astro(w,-5.6,-3.0,2,.6,.3);o.K=astroT(w,4.4,-3.1,2.5,.64,-.3)},
  frame(w,t,dur,cu,ln){const o=w.o;spaceTick(w,t,.06);
   const big=t>=cu[2]&&t<cu[3],small=t>=cu[4];const q1=t>=cu[1]&&t<cu[2],q2=t>=cu[3]&&t<cu[4];
   o.P.pose({t,hop:floatY(t,0)-3.0+(big||small?bounce(t,big?cu[2]:cu[4],.4,.3):0),mouth:mouthAmt(t,cu,ln),tilt:(q1||q2)?.18:0,armA:[.5,(q1||q2)?2.0:.6],look:.3});drift(o.P,t,0);o.K.pose({t,hop:floatY(t,2)-3.1,look:-.3,mouth:0});drift(o.K,t,2);
   let hlp=null;
   o.pl.forEach((p,i)=>{const pi=p.userData.pi,r=PL[pi][3];let sc=1;const isJ=pi===2,isM=pi===1;
    if(big&&isJ){sc=1+.1+bounce(t,cu[2],.6,.1);hlp=p}else if(small&&isM){sc=1.2+bounce(t,cu[4],.6,.15);hlp=p}
    p.scale.setScalar(sc);p.position.y=p.userData.base*sc+(sc>1?0:0)+Math.sin(t*1.3+i)*.06;p.userData.body.rotation.y=t*.22+i});
   if(hlp&&o.hl){const r=PL[hlp.userData.pi][3],sc=hlp.scale.x;o.hl.visible=true;o.hl.position.set(hlp.position.x,hlp.position.y,.2);o.hl.scale.setScalar((r*sc*(hlp.userData.pi===3?2.3:1.55)+Math.sin(t*6)*.08));o.hl.rotation.z=t}else if(o.hl)o.hl.visible=false;
   camKeys(w,t,[{t:0,p:[0,3.8,24],l:[0,3.5,0],f:38},{t:dur,p:[0,3.8,22],l:[0,3.5,0],f:38}]);
   if(t<cu[1])tag(w.g,'BÜYÜKLÜK',200,76,'#5b3fa8',pop(t,.3,.5),null,40);
   if(q1||q2){const k=pop(t,q1?cu[1]:cu[3],.5);w.g.save();w.g.translate(w.W/2,72);w.g.scale(k,k);RR(w.g,0,0,760,92,46,'rgba(255,255,255,.95)','#ffb300',10);T(w.g,q1?'Hangisi EN BÜYÜK?':'Hangisi EN KÜÇÜK?',0,5,56,'#d98300','#fff',0);w.g.restore();
    o.pl.forEach(p=>{const pp=scr(w,V(p.userData.x,p.userData.base*2+1.4,0));qmark(w.g,pp[0],pp[1]+(p.userData.pi===2?-10:20),t+p.userData.pi,pop(t,(q1?cu[1]:cu[3])+.5+p.userData.pi*.12,.45))})}
   if(big)tag(w.g,'EN BÜYÜK!',w.W/2,72,'#2EC27E',pop(t,cu[2],.5),null,60);
   if(small)tag(w.g,'EN KÜÇÜK!',w.W/2,72,'#2EC27E',pop(t,cu[4],.5),null,60);
   o.pl.forEach(p=>{const pi=p.userData.pi;if(t>=cu[2]-.2||t<0){const pp=scr(w,V(p.userData.x,.1,0));tag(w.g,PL[pi][1],pp[0],pp[1],PL[pi][2],pop(t,.5+pi*.1,.5),null,28)}})}},

 // ---- s7: uzay tekerlemesi (yorungede donen gezegenler)
 s7:{fade:'#05041e',build(w){const o=w.o;spaceStage(w,{seed:16,neb:[['255,79,160',-34,6],['46,197,255',34,10],['122,60,255',0,34]],pos:[0,9,10],si:1.9,hi:1.0});
   o.S=makeSun();o.S.position.set(0,2.6,-3);o.S.scale.setScalar(.8);w.scene.add(o.S);
   const sp=[['earth',.7,3.6,.9],['mars',.5,5.6,.7],['jupiter',1.25,8.0,.5],['saturn',.95,10.6,.38]];o.ob=sp.map(([k,r,R,s],i)=>{const p=makePlanet(k,r,{ring:k==='saturn',face:true});w.scene.add(p);const rg=nm(new THREE.TorusGeometry(R,.025,6,120),new THREE.MeshBasicMaterial({color:'#8fa0ff',transparent:true,opacity:.45,fog:false}),[0,2.6,-3],[1,1,1],w.scene);rg.rotation.x=Math.PI/2;return {p,R,s,a0:i*1.7,r}});
   o.P=astro(w,-8.4,2.4,4,.78,.5);o.K=astroT(w,8.4,2.2,4.2,.82,-.5)},
  frame(w,t,dur,cu,ln){const o=w.o;spaceTick(w,t,.1);const S=o.S;S.userData.rays.rotation.z=t*.35;S.scale.setScalar(.8*(1+.06*Math.sin(t*3.1)));
   o.ob.forEach(b=>{const a=b.a0+t*b.s;b.p.position.set(Math.cos(a)*b.R,2.6+Math.sin(t*3.1+b.a0)*.12,-3+Math.sin(a)*b.R*.78);b.p.userData.body.rotation.y=t*.5});
   const beat=Math.abs(Math.sin(t*3.1));
   o.P.pose({t,hop:floatY(t,0)+2.4+beat*.45,mouth:mouthAmt(t,cu,ln),armA:[.5+beat*1.2,2.0+beat*.5],look:.3*Math.sin(t*1.5)});drift(o.P,t,0,.6);
   o.K.pose({t,hop:floatY(t,2)+2.2+Math.abs(Math.sin(t*3.1+1))*.4,look:-.3*Math.sin(t*1.5),mouth:mouthAmt(t,cu,ln)*.5});drift(o.K,t,2,.6);
   camKeys(w,t,[{t:0,p:[0,9.6,17.5],l:[0,1.6,-3],f:42},{t:dur,p:[0,8.8,16.5],l:[0,1.6,-3],f:42}]);
   for(let i=0;i<5;i++){const t0=cu[i],t1=i<4?cu[i+1]:dur;if(t>=t0&&t<t1)banner(w.g,w,['Uzay Tekerlemesi','Roket roket uçuyor, yıldızlara varıyor.','Ay\'a hop hop zıpla, Güneş\'e el salla.','Gezegenler dönüyor, dönüyor, dönüyor.','Pamuk ve Tospik, gökyüzünde gülüyor.'][i],pop(t,t0,.35),70,i?40:50)}}},

 // ---- s8: eve donus
 s8:{fade:'#05041e',build(w){const o=w.o;spaceStage(w,{seed:18,pos:[-6,9,12],si:2.0,hs:'#9ab6ff'});
   o.E=makePlanet('earth',17,{face:false});o.E.position.set(0,-24,-12);w.scene.add(o.E);o.g1=glow('rgba(110,190,255,.7)','rgba(110,190,255,0)',58,w.scene,true);o.g1.position.set(0,-24,-14);
   o.R=rocketAt(w,3.0,6.5,-2,.8,.3);o.P=astro(w,-3.6,1.2,2,1.0,.4);o.K=astroT(w,-.4,-.8,2.6,1.05,-.2)},
  frame(w,t,dur,cu,ln){const o=w.o;spaceTick(w,t,.05);const k=sstep(0,dur,t);
   o.E.position.y=lerp(-26,-18.5,k);o.E.userData.body.rotation.y=t*.06;o.g1.position.y=o.E.position.y;
   o.R.position.y=lerp(6.8,1.2,k)+Math.sin(t*1.3)*.1;o.R.position.x=3.0-k*.4;flame(o.R,t,1,1);
   
   o.P.pose({t,hop:floatY(t,0)+1.2,mouth:mouthAmt(t,cu,ln),wave:t>cu[2]-.1?1:0,look:.3});drift(o.P,t,0);o.K.pose({t,hop:floatY(t,2)-.8,look:-.2,mouth:0});drift(o.K,t,2);
   camKeys(w,t,[{t:0,p:[0,3.2,21],l:[0,2.2,0],f:38},{t:dur,p:[0,2.8,19],l:[0,1.8,0],f:38}]);
   tag(w.g,'EVE DÖNÜŞ',190,76,'#1f74e0',pop(t,.3,.5),null,40);
   if(t>=cu[3])tag(w.g,'Merhaba Dünya!',w.W/2,w.H-56,'#1f74e0',pop(t,cu[3]+.5,.5),null,56)}},

 // ---- s9: gece cimen, uyku
 s9:{fade:'#0b1240',build(w){const o=w.o;skyInit(w,'#070c33','#27378c');w.scene.fog=new THREE.Fog('#1b2868',30,85);o.stars=starField(w,{seed:20,op:1});
   lightRig(w,{sun:'#a9bcff',si:1.2,pos:[7,12,9],hs:'#6a7fe0',hg:'#2a5a55',hi:.62,env:.24,shadow:true});ground(w,{col:'#2e6b58',hills:['#27594a','#245244','#2b6252','#25564a','#27594a'],seed:9});
   o.M=makeMoon();o.M.position.set(-8.4,8.6,-12);w.scene.add(o.M);
   o.R=rocketAt(w,6.6,0,-3.2,1.0,-.5);o.P=astro(w,-2.4,0,1.2,1.3,.3,{blob:true});o.K=astroT(w,2.6,0,1.8,1.25,-.6,{blob:true});
   o.fl=[];const rnd=rngOf(5);for(let i=0;i<14;i++){const g=new THREE.Group();nm(SPH,new THREE.MeshBasicMaterial({color:'#f2ff8a',fog:false}),[0,0,0],[.07,.07,.07],g);const gl=glow('rgba(240,255,120,.9)','rgba(240,255,120,0)',.8,g,true);g.userData={x:(rnd()-.5)*20,y:.8+rnd()*3,z:-6+rnd()*7,ph:rnd()*9,sp:.5+rnd()*.8,gl};w.scene.add(g);o.fl.push(g)}},
  frame(w,t,dur,cu,ln){const o=w.o;o.stars.material.opacity=1;o.M.position.y=8.6+Math.sin(t*.8)*.12;
   o.fl.forEach(f=>{const u=f.userData;f.position.set(u.x+Math.sin(t*u.sp+u.ph)*1.2,u.y+Math.sin(t*u.sp*1.3+u.ph)*.5,u.z+Math.cos(t*u.sp*.7+u.ph)*1.0);u.gl.material.opacity=.5+.5*Math.sin(t*2.2+u.ph*3)**2});
   const yawn=t>cu[2]+.2&&t<cu[2]+2.2,sleepy=t>cu[2]+.6,closed=t>cu[2]+2.0;
   o.P.pose({t,mouth:yawn?.85:mouthAmt(t,cu,ln),up:yawn?1:0,tilt:sleepy?.16:0,laugh:closed?1:0,look:.15,idle:sleepy?.4:1,hop:bounce(t,cu[1],.4,.3)});o.K.pose({t,look:-.2});flame(o.R,t,0);
   camKeys(w,t,[{t:0,p:[0,3.8,18],l:[0,3.6,0],f:36},{t:dur,p:[0,3.8,16],l:[0,3.8,0],f:36}]);
   if(closed){w.cam.updateMatrixWorld(true);const hp=new THREE.Vector3();o.P.head.getWorldPosition(hp);for(let i=0;i<3;i++){const u=((t*.35)+i/3)%1,p=scr(w,V(hp.x+1.0+u*1.5,hp.y+1.3+u*2.4,hp.z));w.g.save();w.g.globalAlpha=Math.sin(u*Math.PI);T(w.g,'Z',p[0],p[1],38+u*34,'#ffffff','#5566cc',7);w.g.restore()}}
   if(t>=cu[2]+.5){const k=pop(t,cu[2]+.5,.6);w.g.save();w.g.translate(w.W/2+200,112);w.g.scale(k,k);RT(w.g,'İyi Geceler!',0,0,108,RAINBOW,16);w.g.restore()}}},

 // ---- kapak
 kapak:{build(w){const o=w.o;spaceStage(w,{seed:22,pos:[8,9,12],si:2.4});
   const sa=makePlanet('saturn',3.6,{ring:true});sa.position.set(7.6,1.4,-8);sa.rotation.z=.18;w.scene.add(sa);o.sa=sa;
   const mn=makePlanet('moon',1.6,{});mn.position.set(-7.4,1.2,-12);w.scene.add(mn);
   o.R=rocketAt(w,-8.6,-2.4,-3,.9,.4);o.R.rotation.z=-.5;
   o.P=astro(w,-1.6,-2.9,3,1.35,.1);o.K=astroT(w,3.4,-3.1,3.2,1.25,-.5);
   o.st=[[-11.4,5.2],[-4.4,4.4],[11.6,6.2]].map(([x,y],i)=>{const s=makeStar(['#ffd23f','#ff9ec4','#9fe0ff'][i%3],.95);s.position.set(x,y,-4);s.castShadow=false;w.scene.add(s);return s})},
  frame(w,t,dur,cu,ln){const o=w.o;o.P.pose({t:1.2,hop:-2.9,mouth:.8,wave:1,look:.1});o.K.pose({t:1.2,hop:-3.1,mouth:.5,look:-.3});flame(o.R,1.2,1,1.1);
   o.st.forEach((s,i)=>{s.rotation.y=[.35,-.3,.4][i];s.rotation.z=[.15,-.2,.25][i]});
   camKeys(w,0,[{t:0,p:[0,3.4,22],l:[0,3.4,0],f:40}]);
   RT(w.g,'Uzaya Yolculuk',w.W/2,92,118,RAINBOW,18);T(w.g,'Gezegenleri Öğreniyoruz',w.W/2,186,58,'#ffffff','#2b2f8a',12)}}
};
