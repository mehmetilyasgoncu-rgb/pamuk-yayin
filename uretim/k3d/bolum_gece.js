// 3D bolum: Gece ve Gunduz (Pamuk + Tospik). Gunduz (gunes) -> aksam -> gece (ay, yildiz, atesboceği), quiz, yildiz sayma, uyku tekerlemesi.
import {THREE,M,mesh,SPH,RoundedBoxGeometry,makePamuk,makeTospik,makeStar,makeTree,makeFlower,makeCloud,T,RT,RR,RAINBOW,mouthAmt,camKeys,pop,bounce,sstep,clamp,lerp} from './motor.js';

const C=h=>new THREE.Color(h);
const nm=(g,m,p=[0,0,0],s=[1,1,1],par=null)=>{const o=mesh(g,m,p,s,par);o.castShadow=false;o.receiveShadow=false;return o};

// ---- gun/gece paleti: m=0 gunduz, 1 aksam, 2 gece
const MOODS=[
 {top:'#4aa8ff',bot:'#e3f5ff',fog:'#d6efff',sun:'#fff3d6',si:2.2,hs:'#cfe9ff',hg:'#8ad66a',hi:.7,env:.4,gr:'#7fd653',lp:[-6,13,10]},
 {top:'#6a5bb8',bot:'#ffb36b',fog:'#ffc7a0',sun:'#ff9a55',si:1.7,hs:'#ffb88a',hg:'#8a6a4a',hi:.6,env:.3,gr:'#76a850',lp:[-13,6.5,9]},
 {top:'#070c33',bot:'#27378c',fog:'#1b2868',sun:'#a9bcff',si:1.15,hs:'#6a7fe0',hg:'#2a5a55',hi:.62,env:.24,gr:'#2e6b58',lp:[7,12,9]}];

const _gt={};
function glowTex(c0,c1){const k=c0+c1;if(_gt[k])return _gt[k];const cv=document.createElement('canvas');cv.width=cv.height=128;const g=cv.getContext('2d'),rg=g.createRadialGradient(64,64,0,64,64,64);rg.addColorStop(0,c0);rg.addColorStop(1,c1);g.fillStyle=rg;g.fillRect(0,0,128,128);return _gt[k]=new THREE.CanvasTexture(cv)}
function glow(c0,c1,size,par,add=false){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex(c0,c1),fog:false,depthWrite:false,transparent:true,blending:add?THREE.AdditiveBlending:THREE.NormalBlending}));s.scale.set(size,size,1);if(par)par.add(s);return s}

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

function makeStars(){const g=new THREE.Group(),mt=new THREE.MeshBasicMaterial({color:'#fffbe0',fog:false,transparent:true,opacity:1});let r=7;const rnd=()=>((r=(r*9301+49297)%233280)/233280);
 const st=[];for(let i=0;i<150;i++){const s=nm(SPH,mt,[(rnd()-.5)*70,5+rnd()*16,-22-rnd()*14],[1,1,1],g);const sz=.05+rnd()*.1;s.userData={sz,ph:rnd()*9,sp:1+rnd()*2.5};s.scale.setScalar(sz);st.push(s)}
 g.userData={mt,st};return g}

function makeFlies(){const g=new THREE.Group(),fl=[],mt=new THREE.MeshBasicMaterial({color:'#f2ff8a',fog:false});let r=11;const rnd=()=>((r=(r*9301+49297)%233280)/233280);
 for(let i=0;i<18;i++){const f=new THREE.Group();nm(SPH,mt,[0,0,0],[.07,.07,.07],f);const gl=glow('rgba(240,255,120,.9)','rgba(240,255,120,0)',.8,f,true);
  f.userData={x:(rnd()-.5)*22,y:.8+rnd()*3.4,z:-7+rnd()*7.5,ph:rnd()*9,sp:.5+rnd()*.8,gl};g.add(f);fl.push(f)}
 g.userData.fl=fl;return g}

// ---- sahne kurulumu (isik, dunya, gok cisimleri)
function stage(w,{seed=1,sunX=9.5,moonX=-8.5,clouds=3,flowers=12}={}){
 const S=w.scene,o=w.o;
 const cv=document.createElement('canvas');cv.width=4;cv.height=256;o.skyG=cv.getContext('2d');o.skyTex=new THREE.CanvasTexture(cv);o.skyTex.colorSpace=THREE.SRGBColorSpace;S.background=o.skyTex;S.fog=new THREE.Fog('#d6efff',28,80);
 const d=new THREE.DirectionalLight('#fff3d6',2.2);d.position.set(-6,13,10);d.castShadow=true;d.shadow.mapSize.set(1024,1024);
 Object.assign(d.shadow.camera,{left:-15,right:15,top:14,bottom:-14,near:1,far:45});d.shadow.camera.updateProjectionMatrix();d.shadow.radius=4;d.shadow.bias=-.0004;d.shadow.normalBias=.02;S.add(d);
 const h=new THREE.HemisphereLight('#cfe9ff','#8ad66a',.7);S.add(h);S.environment=w.envTex;S.environmentIntensity=.4;w.sun=d;w.hemi=h;
 let r=seed*9301+49297;const rnd=()=>((r=(r*9301+49297)%233280)/233280);
 const gm=new THREE.MeshStandardMaterial({color:'#7fd653',roughness:.95});const gr=mesh(new THREE.CircleGeometry(80,64),gm);gr.rotation.x=-Math.PI/2;gr.castShadow=false;S.add(gr);o.gmat=gm;
 o.hills=[];for(const [x,z,s,c] of [[-22,-26,12,'#6cc94a'],[14,-32,16,'#5fbf44'],[34,-18,11,'#72d04e'],[-4,-40,18,'#66c648'],[-40,-12,13,'#6cc94a']]){
   const m=new THREE.MeshStandardMaterial({color:c,roughness:.95});o.hills.push([m,C(c)]);const hs=mesh(SPH,m,[x,-s*.55,z],[s*1.4,s,s*1.2],S);hs.castShadow=false}
 for(const [x,z,s] of [[-13,-9,1.6],[-8,-14,1.3],[11,-10,1.8],[17,-5,1.3],[-18,-4,1.5],[6,-16,1.4]]){const tr=makeTree(s);tr.position.set(x,0,z);S.add(tr)}
 for(let i=0;i<flowers;i++){const f=makeFlower(['#ff7ab0','#ffd23f','#ffffff','#b58cff','#ff8a5c'][i%5],1+rnd()*.5);f.position.set((rnd()-.5)*36,0,-2-rnd()*10+(i%3==0?7:0));f.rotation.y=rnd()*6;S.add(f)}
 o.clouds=[];for(let i=0;i<clouds;i++){const c=makeCloud(1.4+rnd());c.position.set(-18+i*14+rnd()*4,11+rnd()*4,-20-rnd()*8);c.userData={x0:c.position.x,s0:c.scale.x};S.add(c);o.clouds.push(c)}
 o.sunG=makeSun();o.sunG.position.set(sunX,8.6,-12);S.add(o.sunG);
 o.moonG=makeMoon();o.moonG.position.set(moonX,-3.5,-12);S.add(o.moonG);
 o.stars=makeStars();S.add(o.stars);o.flies=makeFlies();S.add(o.flies);
 o.sunX=sunX;o.moonX=moonX;
}
function setSky(w,t,m,ov={}){const o=w.o,i=m<1?0:1,k=clamp(m<1?m:m-1),a=MOODS[i],b=MOODS[i+1];
 const L=p=>C(a[p]).lerp(C(b[p]),k),N=p=>lerp(a[p],b[p],k);
 const g=o.skyG,gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,'#'+L('top').getHexString());gr.addColorStop(1,'#'+L('bot').getHexString());g.fillStyle=gr;g.fillRect(0,0,4,256);o.skyTex.needsUpdate=true;
 w.scene.fog.color.copy(L('fog'));
 w.sun.color.copy(L('sun'));w.sun.intensity=N('si');w.sun.position.set(lerp(a.lp[0],b.lp[0],k),lerp(a.lp[1],b.lp[1],k),lerp(a.lp[2],b.lp[2],k));
 w.hemi.color.copy(L('hs'));w.hemi.groundColor.copy(L('hg'));w.hemi.intensity=N('hi');w.scene.environmentIntensity=N('env');
 o.gmat.color.copy(L('gr'));
 const nf=sstep(.3,2,m);o.hills.forEach(([mt,base])=>mt.color.copy(base).multiplyScalar(lerp(1,.4,nf)).lerp(C('#2a4a78'),sstep(.8,2,m)*.3));
 // gok cisimleri
 const sunY=ov.sunY!=null?ov.sunY:(m<1?lerp(8.6,2.4,sstep(.15,1,m)):lerp(2.4,-3.8,sstep(1,1.5,m))),moonY=ov.moonY!=null?ov.moonY:lerp(-3.6,9.8,sstep(1.15,1.9,m));
 o.sunG.position.y=sunY;o.sunG.position.x=ov.sunX!=null?ov.sunX:o.sunX;o.sunG.userData.rays.rotation.z=t*.25;o.sunG.visible=sunY>-5.6;
 o.moonG.position.y=moonY+Math.sin(t*.8)*.12;o.moonG.position.x=ov.moonX!=null?ov.moonX:o.moonX;o.moonG.visible=moonY>-5.6;
 // yildiz, atesboceği, bulut
 const so=ov.starOp!=null?ov.starOp:clamp((m-1.4)*2);o.stars.visible=so>.02;o.stars.userData.mt.opacity=so;
 o.stars.userData.st.forEach(s=>{const u=s.userData;s.scale.setScalar(u.sz*(1+.35*Math.sin(t*u.sp+u.ph)))});
 const fo=ov.flyOp!=null?ov.flyOp:clamp((m-1.65)*3);o.flies.visible=fo>.02;
 o.flies.userData.fl.forEach(f=>{const u=f.userData;f.position.set(u.x+Math.sin(t*u.sp+u.ph)*1.2,u.y+Math.sin(t*u.sp*1.3+u.ph)*.5,u.z+Math.cos(t*u.sp*.7+u.ph)*1.0);u.gl.material.opacity=fo*(.45+.55*Math.sin(t*2.2+u.ph*3)*Math.sin(t*2.2+u.ph*3))});
 o.clouds.forEach((c,j)=>{const s=1-sstep(.55,1.05,m);c.visible=s>.03;c.scale.setScalar(Math.max(.01,c.userData.s0*s));c.position.x=c.userData.x0+t*.1*(j+1)})}

// ---- karakterler
function pam(w,x,z=0,s=1.15,ry=.25,o={}){const P=makePamuk(o);P.root.position.set(x,0,z);P.root.scale.setScalar(s);P.root.rotation.y=ry;w.scene.add(P.root);return P}
function tos(w,x,z=0,s=1.2,ry=-.5){const K=makeTospik();K.root.position.set(x,0,z);K.root.scale.setScalar(s);K.root.rotation.y=ry;w.scene.add(K.root);return K}
const scr=(w,v)=>{w.cam.updateMatrixWorld(true);const p=v.clone().project(w.cam);return[(p.x*.5+.5)*w.W,(-p.y*.5+.5)*w.H]};

// ---- 2D bindirme ikonlari
function sunIcon(g,x,y,r){g.save();g.translate(x,y);g.strokeStyle='#ffb300';g.lineWidth=r*.14;g.lineCap='round';
 for(let i=0;i<10;i++){const a=i/10*Math.PI*2;g.beginPath();g.moveTo(Math.cos(a)*r*.64,Math.sin(a)*r*.64);g.lineTo(Math.cos(a)*r*.94,Math.sin(a)*r*.94);g.stroke()}
 g.beginPath();g.arc(0,0,r*.5,0,7);g.fillStyle='#ffd93b';g.fill();g.lineWidth=r*.07;g.stroke();
 g.fillStyle='#7a3a00';g.beginPath();g.arc(-r*.17,-r*.08,r*.055,0,7);g.arc(r*.17,-r*.08,r*.055,0,7);g.fill();
 g.beginPath();g.arc(0,r*.02,r*.23,.15*Math.PI,.85*Math.PI);g.lineWidth=r*.05;g.strokeStyle='#7a3a00';g.stroke();g.restore()}
function star2(g,x,y,r,col='#ffd23f'){g.save();g.translate(x,y);g.beginPath();for(let i=0;i<10;i++){const rr=i%2?r*.45:r,a=i/10*Math.PI*2-Math.PI/2;i?g.lineTo(Math.cos(a)*rr,Math.sin(a)*rr):g.moveTo(Math.cos(a)*rr,Math.sin(a)*rr)}g.closePath();g.fillStyle=col;g.fill();g.lineWidth=r*.12;g.strokeStyle='#fff';g.lineJoin='round';g.stroke();g.restore()}
function moonIcon(g,x,y,r,stars=false){g.save();g.translate(x,y);g.save();g.beginPath();g.arc(0,0,r*.72,0,7);g.clip();
 g.beginPath();g.rect(-r,-r,2*r,2*r);g.moveTo(r*.9,-r*.1);g.arc(r*.3,-r*.1,r*.6,0,7);g.fillStyle='#ffe27a';g.fill('evenodd');g.restore();

 g.fillStyle='#8a6200';g.beginPath();g.arc(-r*.34,-r*.1,r*.05,0,7);g.fill();
 if(stars){star2(g,r*.55,-r*.5,r*.2);star2(g,r*.75,r*.1,r*.14);star2(g,r*.45,r*.5,r*.16)}g.restore()}
function pill(g,txt,x,y,col,icon,k=1){if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);RR(g,0,0,330,86,43,'rgba(255,255,255,.94)',col,9);icon(g,-114,0,34);T(g,txt,36,5,44,col,'#fff',0);g.restore()}

// ---- yatak (uyku sahnesi)
const BX=-1.4;
function makeBed(w){const g=new THREE.Group(),S=1.2;g.position.x=BX;w.scene.add(g);
 mesh(new RoundedBoxGeometry(6.6,.55,3.2,4,.12),M('#b9772f',.7),[0,.28,0],[1,1,1],g);
 mesh(new RoundedBoxGeometry(6.2,.5,3.0,4,.2),M('#f6f3ff',.8),[0,.76,0],[1,1,1],g);
 mesh(new RoundedBoxGeometry(.4,2.4,3.2,4,.12),M('#9a5f22',.7),[-3.2,1.2,0],[1,1,1],g);
 const pil=mesh(SPH,M('#ffffff',.9),[-1.95,1.3,0],[1.25,.36,1.05],g);pil.rotation.z=.04;
 const P=pam(w,BX-1.95+2.35*S+.05,0,S,0);P.root.rotation.z=Math.PI/2;P.root.position.y=2.12;P.root.traverse(o=>{if(o.material&&o.material.transparent&&o.material.type==='MeshBasicMaterial')o.visible=false});
 const bl=new THREE.Group();bl.position.set(BX+.4,0,0);w.scene.add(bl);
 mesh(new RoundedBoxGeometry(2.7,2.6,2.8,5,.55),M('#5b7bff',.75),[.0,2.3,0],[1,1,1],bl);
 for(const sx of[-.1,.75,1.5])mesh(new RoundedBoxGeometry(.3,2.66,2.86,3,.12),M('#ffd23f',.7),[sx-.3,2.3,0],[1,1,1],bl);
 mesh(new RoundedBoxGeometry(.5,2.5,2.9,4,.2),M('#ffffff',.8),[-1.35,2.3,0],[1,1,1],bl);
 return P}
function zzz(w,g,t,P,k){if(k<.02)return;const hp=new THREE.Vector3();P.head.getWorldPosition(hp);
 for(let i=0;i<3;i++){const u=((t*.35)+i/3)%1,p=scr(w,new THREE.Vector3(hp.x+.9+u*1.5,hp.y+1.3+u*2.4,hp.z));g.save();g.globalAlpha=Math.sin(u*Math.PI)*k;T(g,'Z',p[0],p[1],38+u*34,'#ffffff','#5566cc',7);g.restore()}}

// ---- ortak sahneler
function bedScene(seed,opts={}){return{
 fade:'#0b1240',
 build(w){stage(w,{seed,clouds:0,flowers:8});w.o.P=makeBed(w);w.o.K=tos(w,4.8,.8,1.25,-.75)},
 frame(w,t,dur,cu,ln){const o=w.o,P=o.P;setSky(w,t,2);
  const closed=opts.closedAt!=null?t>cu[opts.closedAt]:false;
  P.pose({t,hop:2.12,mouth:mouthAmt(t,cu,ln)*.7,tilt:-Math.PI/2+.1,laugh:closed?1:0,look:0,idle:.5});
  o.K.pose({t,mouth:0,look:-.35});
  o.sunG.visible=false;
  opts.cam(w,t,dur,cu);opts.over&&opts.over(w,t,dur,cu,P)}}}

// ---- sahneler
export const scenes={
 s0:{build(w){stage(w,{seed:3,sunX:13.4});w.o.P=pam(w,-2.4,0,1.3,.1);w.o.K=tos(w,16,.5,1.25,-1.55)},
  frame(w,t,dur,cu,ln){const o=w.o;setSky(w,t,0);
   o.P.pose({t,wave:sstep(.3,.8,t),mouth:mouthAmt(t,cu,ln),look:.12*Math.sin(t),hop:bounce(t,cu[1],.4,.35)});
   o.K.root.position.x=lerp(15,4.3,sstep(0,2.6,t));o.K.root.rotation.y=lerp(-1.55,-.55,sstep(2.3,3.1,t));o.K.pose({t,walk:t<2.7?1:0,look:.1});
   camKeys(w,t,[{t:0,p:[0,3.4,17.5],l:[0,3.4,0],f:36},{t:dur,p:[0,3.5,15],l:[0,3.4,0],f:36}]);
   const k=pop(t,.2,.7);w.g.save();w.g.translate(w.W/2-40,98);w.g.scale(k,k);RT(w.g,'Gece ve Gündüz',0,0,98,RAINBOW,16);w.g.restore();
   const k2=pop(t,1.1,.6);if(k2>.02){w.g.save();w.g.translate(w.W/2-40,w.H-66);w.g.scale(k2,k2);RR(w.g,0,0,760,86,43,'rgba(255,255,255,.93)','#7A55C8',9);sunIcon(w.g,-322,0,34);moonIcon(w.g,322,0,34,true);T(w.g,'Güneş mi? Ay mı?',0,5,46,'#5B3FA8','#fff',0);w.g.restore()}}},

 s1:{build(w){stage(w,{seed:5,sunX:8.5});w.o.P=pam(w,-3.4,0,1.25,.25)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;setSky(w,t,0);const sp=t>cu[1]+.2;
   P.pose({t,mouth:mouthAmt(t,cu,ln),armA:[.4,sp?2.45+Math.sin(t*3)*.05:.5],look:.15,hop:bounce(t,cu[1],.4,.35)});
   o.sunG.scale.setScalar(1+bounce(t,cu[2],.9,.1));
   const W_=[0,3.4,17],Wl=[0,3.4,0],Cp=[3.2,4.7,11.5],Cl=[6,6.4,-12];
   camKeys(w,t,[{t:0,p:W_,l:Wl,f:36},{t:cu[1]-.1,p:W_,l:Wl,f:36},{t:cu[1]+1.3,p:Cp,l:Cl,f:34},{t:cu[3]-.2,p:Cp,l:Cl,f:34},{t:cu[3]+.9,p:W_,l:Wl,f:36},{t:dur,p:W_,l:Wl,f:36}]);
   pill(w.g,'GÜNDÜZ',215,76,'#e69500',sunIcon,pop(t,cu[0]+.15,.5))}},

 s2:{build(w){stage(w,{seed:7});w.o.P=pam(w,-3.6,1,1.2,.5);w.o.K=tos(w,3.8,1,1.25,-.9);
   const b=new THREE.Group();mesh(SPH,M('#ff4b5c',.35,0,{clearcoat:1}),[0,0,0],[.6,.6,.6],b);const rg=mesh(new THREE.TorusGeometry(.6,.09,10,28),M('#ffffff',.4),[0,0,0],[1,1,1],b);rg.rotation.x=Math.PI/2;const rg2=mesh(new THREE.TorusGeometry(.6,.09,10,28),M('#ffd23f',.4),[0,0,0],[1,1,1],b);rg2.rotation.y=Math.PI/2;w.scene.add(b);w.o.ball=b},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;setSky(w,t,0);
   const ph=(t*.55)%2,k=ph%1,dir=ph<1?1:-1,bx=ph<1?lerp(-2.3,2.5,k):lerp(2.5,-2.3,k);
   o.ball.position.set(bx,.75+3.2*4*k*(1-k),1);o.ball.rotation.z=t*5;o.ball.rotation.x=t*3;
   const nearP=ph>1.78||ph<.2,nearK=ph>.78&&ph<1.2;
   P.pose({t,mouth:mouthAmt(t,cu,ln),hop:.45*Math.abs(Math.sin(t*3.2)),armA:[.5,nearP?2.2:.6],look:.25});
   o.K.pose({t,walk:.4,mouth:nearK?.5:0,hop:nearK?.3:0,look:-.25});
   camKeys(w,t,[{t:0,p:[0,3.5,18],l:[0,3.2,0],f:36},{t:dur,p:[0,3.7,16],l:[0,3.2,0],f:36}]);
   pill(w.g,'GÜNDÜZ',215,76,'#e69500',sunIcon,1)}},

 s3:{fade:'#7a4aa0',build(w){stage(w,{seed:9,sunX:8});w.o.P=pam(w,-3.2,0,1.25,.3);w.o.K=tos(w,3.9,0,1.25,-.6)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;const m=lerp(.2,1.3,sstep(.4,dur-1.0,t));setSky(w,t,m);
   const yawn=t>cu[2]+.5&&t<cu[2]+2.6,sleepy=t>cu[2]+.6;
   P.pose({t,mouth:yawn?.85:mouthAmt(t,cu,ln),up:yawn?1:0,tilt:sleepy?.14:0,laugh:sleepy&&!yawn?1:0,look:.15,idle:sleepy?.4:1});
   o.K.pose({t,walk:0,mouth:0,look:-.2});
   camKeys(w,t,[{t:0,p:[0,3.4,17],l:[0,3.8,0],f:36},{t:dur,p:[0,3.4,14.5],l:[0,3.6,0],f:36}]);
   pill(w.g,'AKŞAM',215,76,'#d9532b',(g,x,y,r)=>{sunIcon(g,x,y,r)},pop(t,cu[0]+.15,.5))}},

 s4:{fade:'#0b1240',build(w){stage(w,{seed:11,moonX:-8.2});w.o.P=pam(w,-3.0,0,1.25,.3);w.o.K=tos(w,3.9,0,1.25,-.6)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;setSky(w,t,2);o.sunG.visible=false;const sp=t>cu[1]+.2;
   P.pose({t,mouth:mouthAmt(t,cu,ln),armA:[sp?2.45+Math.sin(t*3)*.05:.4,.5],look:-.2,hop:bounce(t,cu[1],.4,.3)});
   o.K.pose({t,walk:0,look:-.2});
   o.moonG.scale.setScalar(1+bounce(t,cu[2],.9,.08));
   const W_=[0,3.4,17],Wl=[0,3.8,0],Cp=[-1.0,3.9,15.6],Cl=[-3.2,4.8,-12];
   camKeys(w,t,[{t:0,p:W_,l:Wl,f:36},{t:cu[1]-.1,p:W_,l:Wl,f:36},{t:cu[1]+1.3,p:Cp,l:Cl,f:34},{t:cu[3]-.2,p:Cp,l:Cl,f:34},{t:cu[3]+.9,p:W_,l:Wl,f:36},{t:dur,p:W_,l:Wl,f:36}]);
   pill(w.g,'GECE',215,76,'#4a5bd0',(g,x,y,r)=>moonIcon(g,x+14,y,r*1.15,false),pop(t,cu[0]+.15,.5))}},

 s5:{fade:'#0b1240',build(w){stage(w,{seed:13});w.o.P=pam(w,-6.2,1,1.2,.35);w.o.K=tos(w,6.6,1,1.2,-.7);
   w.o.bs=[];const xs=[-5.8,-2.9,0,2.9,5.8],ys=[7.4,8.6,7.2,8.6,7.4];xs.forEach((x,i)=>{const s=makeStar('#ffd23f',1.0);s.position.set(x,ys[i],-2);s.castShadow=false;s.userData={x,y:ys[i]};const gl=glow('rgba(255,230,120,.8)','rgba(255,230,120,0)',4.6,s,true);w.scene.add(s);w.o.bs.push(s)})},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;setSky(w,t,2,{moonX:-15});o.sunG.visible=false;
   const times=[1,2,3,4,5].map(i=>cu[i]);let hop=0;for(const c of times)hop=Math.max(hop,bounce(t,c,.35,.45));
   P.pose({t,hop,mouth:mouthAmt(t,cu,ln),armA:[.4,2.3+Math.sin(t*2.5)*.06],look:.25});o.K.pose({t,look:-.25});
   camKeys(w,t,[{t:0,p:[0,3.8,19],l:[0,4.6,0],f:38},{t:dur,p:[0,4.0,17.5],l:[0,4.8,0],f:38}]);
   o.bs.forEach((s,i)=>{const k=pop(t,times[i]-.05,.55);s.visible=k>.02;s.scale.setScalar(Math.max(.001,k));s.position.y=s.userData.y+Math.sin(t*1.7+i)*.18;s.rotation.y=Math.sin(t*1.3+i)*.35;s.rotation.z=Math.sin(t*1.1+i*2)*.12});
   let c=times.filter(x=>t>=x).length;
   o.bs.forEach((s,i)=>{if(t>=times[i]){const p=scr(w,new THREE.Vector3(s.userData.x,s.userData.y-1.7,-2)),k=pop(t,times[i]+.05,.4);w.g.save();w.g.translate(p[0],p[1]);w.g.scale(k,k);w.g.beginPath();w.g.arc(0,0,40,0,7);w.g.fillStyle='#ffb300';w.g.fill();w.g.lineWidth=8;w.g.strokeStyle='#fff';w.g.stroke();T(w.g,String(i+1),0,5,54,'#fff','rgba(0,0,0,.25)',8);w.g.restore()}});
   const fin=cu[6];if(t>=fin){const k=pop(t,fin,.5);w.g.save();w.g.translate(w.W/2,w.H-56);w.g.scale(k,k);RR(w.g,0,0,560,84,42,'rgba(255,255,255,.93)','#ffb300',10);T(w.g,'5 YILDIZ',0,4,54,'#d98300','#fff',0);w.g.restore()}
   pill(w.g,'GECE',215,76,'#4a5bd0',(g,x,y,r)=>moonIcon(g,x+14,y,r*1.15,false),1)}},

 s6:{build(w){stage(w,{seed:15,moonX:-8.2});w.o.P=pam(w,-7.0,.5,1.15,.4);w.o.K=tos(w,7.2,.5,1.15,-.7)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;const m=sstep(cu[2]-.9,cu[2]+.2,t)*2;setSky(w,t,m);o.sunG.visible=m<1.45;
   const a1=t>cu[1],a2=t>cu[3];
   P.pose({t,mouth:mouthAmt(t,cu,ln),hop:bounce(t,cu[1],.4,.4)+bounce(t,cu[3],.4,.4),armA:[.4,(a1&&t<cu[2])||a2?2.1:.5],look:.3});o.K.pose({t,look:-.3});
   camKeys(w,t,[{t:0,p:[0,3.6,18],l:[0,3.6,0],f:36},{t:dur,p:[0,3.7,17],l:[0,3.6,0],f:36}]);
   const Q=[{t0:cu[0]+.8,ta:cu[1],te:cu[2]-.2,good:0},{t0:cu[2]+.8,ta:cu[3],te:dur+1,good:1}];
   Q.forEach((q,qi)=>{const k=pop(t,q.t0,.5)*(1-sstep(q.te,q.te+.35,t));if(k<.02)return;
    [0,1].forEach(i=>{const ok=t>=q.ta&&i===q.good,x=w.W/2+(i?1:-1)*200,y=250,kk=k*(ok?1+bounce(t,q.ta,.5,.14):1);w.g.save();w.g.translate(x,y);w.g.scale(kk,kk);
     RR(w.g,0,0,340,320,44,ok?'#d9ffe3':'#ffffff',ok?'#2EC27E':'#9bb7d6',ok?14:8);
     if(i===0){sunIcon(w.g,0,-34,100);T(w.g,'GÜNEŞ',0,98,52,'#c47a00','#fff',0)}else{moonIcon(w.g,0,-34,100,qi===1);T(w.g,qi===1?'AY ve YILDIZ':'AY',0,98,qi===1?38:52,'#4a5bd0','#fff',0)}
     w.g.restore()})});
   const kt=pop(t,.2,.6);if(t<cu[0]+.8){w.g.save();w.g.translate(w.W/2,w.H-56);w.g.scale(kt,kt);RT(w.g,'Soru Zamanı!',0,0,72,RAINBOW,14);w.g.restore()}}},

 s7:{build(w){stage(w,{seed:17,moonX:-8.2});w.o.P=pam(w,0,2.2,1.0,0);w.o.K=tos(w,5.6,1,1.0,-.7)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;const m=sstep(cu[2]-.8,cu[2]+.3,t)*2;setSky(w,t,m);o.sunG.visible=m<1.45;
   const night=t>cu[2];
   P.pose({t,mouth:mouthAmt(t,cu,ln),hop:bounce(t,cu[1],.4,.35)+bounce(t,cu[2],.4,.2),armA:[night?2.3:.4,night?.5:2.3],look:0,laugh:0});o.K.pose({t,look:-.3});
   camKeys(w,t,[{t:0,p:[0,3.6,18],l:[0,3.6,0],f:36},{t:dur,p:[0,3.7,16.5],l:[0,3.6,0],f:36}]);
   const cardL=pop(t,cu[1]-.1,.55),cardR=pop(t,cu[2]-.1,.55);
   if(cardL>.02){w.g.save();w.g.translate(w.W/2-310,260);w.g.scale(cardL,cardL);RR(w.g,0,0,440,380,48,'#fff8dc','#e69500',10);sunIcon(w.g,0,-60,104);T(w.g,'GÜNDÜZ',0,70,58,'#c47a00','#fff',0);T(w.g,'oyun oynarız',0,132,44,'#8a5a00','#fff',0);w.g.restore()}
   if(cardR>.02){w.g.save();w.g.translate(w.W/2+310,260);w.g.scale(cardR,cardR);RR(w.g,0,0,440,380,48,'#232d7a','#8f9cff',10);moonIcon(w.g,0,-60,108,true);T(w.g,'GECE',0,70,58,'#ffe27a','#232d7a',0);T(w.g,'uyuruz',0,132,44,'#cfd6ff','#232d7a',0);w.g.restore()}}},

 s8:bedScene(19,{closedAt:3,
  cam:(w,t,dur,cu)=>camKeys(w,t,[{t:0,p:[0,3.8,16.5],l:[-.6,2.8,0],f:35},{t:dur,p:[.3,3.6,14.2],l:[-.6,2.8,0],f:35}]),
  over:(w,t,dur,cu,P)=>{const g=w.g;const k=pop(t,.2,.6);g.save();g.translate(w.W/2,w.H-54);g.scale(k,k);RT(g,'Uyku Tekerlemesi',0,0,70,RAINBOW,14);g.restore();
   zzz(w,g,t,P,sstep(cu[3],cu[3]+.8,t));
   }}),

 s9:bedScene(21,{closedAt:0,
  cam:(w,t,dur,cu)=>camKeys(w,t,[{t:0,p:[.3,3.6,14.2],l:[-.6,2.8,0],f:35},{t:dur,p:[0,4.6,19],l:[-.4,3.4,0],f:36}]),
  over:(w,t,dur,cu,P)=>{const g=w.g;const k=pop(t,cu[1]-.1,.6);g.save();g.translate(w.W/2,110);g.scale(k,k);RT(g,'İyi Geceler!',0,0,112,RAINBOW,16);g.restore();zzz(w,g,t,P,1)}}),

 kapak:{build(w){stage(w,{seed:23,sunX:-8,moonX:8.6});w.o.P=pam(w,.2,1.2,1.35,.1);w.o.K=tos(w,4.6,1.2,1.2,-.5)},
  frame(w,t,dur,cu,ln){const o=w.o;setSky(w,1.2,1.0,{sunY:4.8,moonY:6.4,starOp:.85,flyOp:0,sunX:-8.2,moonX:8.8});
   o.P.pose({t:1.2,mouth:.8,wave:1,up:0,look:.1});o.K.pose({t:1.2,mouth:.5,look:-.3});
   camKeys(w,0,[{t:0,p:[0,4.6,17.5],l:[0,4.6,0],f:38}]);
   RT(w.g,'Gece ve Gündüz',w.W/2,92,112,RAINBOW,18);T(w.g,'Güneş mi? Ay mı?',w.W/2,184,60,'#ffffff','#2b2f8a',12)}}
};
