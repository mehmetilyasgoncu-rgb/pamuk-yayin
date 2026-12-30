// 3D bolum: Sag ve Sol - Hazine Haritasi (Pamuk + Tospik).
// Kamera hep Pamuk'un ARKASINDA: Pamuk'un sagi = ekranin sagi (yon karismasin). Rota: ileri -> saga don -> kopru -> sola don -> ileri -> hazine.
import {THREE,M,mesh,SPH,RoundedBoxGeometry,makePamuk,makeTospik,makeBalloon,makeTree,makeStar,makeCloud,meadow,lights,T,RT,RR,RAINBOW,mouthAmt,camKeys,pop,bounce,sstep,clamp,lerp} from './motor.js';

const PI=Math.PI,RB=(a,b,c,r=.08)=>new RoundedBoxGeometry(a,b,c,3,r);
const SPHL=new THREE.SphereGeometry(1,12,9);
const V3=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
const CR='#1fa463',CL='#f28a1c',CF='#2f7fd6';
const WORD={R:['SAĞ',CR],L:['SOL',CL],F:['İLERİ',CF]};
const P0=[0,8],P1=[0,-2],P2=[9,-2],P3=[9,-13.4],CH=[9,-16.4],TR=[12.2,-19.6];

// ---------------- yardimcilar ----------------
const rng=seed=>{let r=seed*9301+49297;return()=>((r=(r*9301+49297)%233280)/233280)};
function dseg(x,z,a,b){const dx=b[0]-a[0],dz=b[1]-a[1],L=dx*dx+dz*dz,u=L?clamp(((x-a[0])*dx+(z-a[1])*dz)/L):0;return Math.hypot(x-(a[0]+u*dx),z-(a[1]+u*dz))}
const CORR=[[[0,24],[0,-3.4]],[[-14,-2],[10.4,-2]],[[9,12],[9,-17]]];
const inStream=x=>x>1.9&&x<7.7;
const freeRoute=(x,z,m)=>!inStream(x)&&CORR.every(([a,b])=>dseg(x,z,a,b)>m)&&Math.hypot(x-CH[0],z-CH[1])>m+1&&Math.hypot(x-TR[0],z-TR[1])>m+2;
const freeCenter=(x,z,m)=>!(Math.abs(x)<8+m&&z>-7-m&&z<24);
const scr=(w,v)=>{w.cam.updateMatrixWorld(true);const p=v.clone().project(w.cam);return[(p.x*.5+.5)*w.W,(-p.y*.5+.5)*w.H]};
const tipPos=(w,P,i)=>{P.root.updateMatrixWorld(true);const v=V3(0,-1.0,0);P.arms[i].localToWorld(v);return scr(w,v)};
const noShadow=o=>o.traverse(c=>{if(c.isMesh)c.castShadow=false});
function lowFlower(c,s){const g=new THREE.Group();mesh(new THREE.CylinderGeometry(.04,.05,.7,6),M('#3da83a'),[0,.35,0],[1,1,1],g);
  for(let i=0;i<5;i++){const a=i/5*PI*2;mesh(SPHL,M(c,.6),[Math.cos(a)*.18,.75,Math.sin(a)*.18],[.14,.1,.14],g)}mesh(SPHL,M('#ffd23f',.5),[0,.78,0],[.1,.1,.1],g);g.scale.setScalar(s);return g}
function lowBush(s){const g=new THREE.Group(),cs=['#2fa84a','#3dbb55','#27963f'];
  [[0,.9,0,1.5,1.1,1.1,0],[-1.3,.7,.1,1.1,.85,.95,1],[1.3,.7,.1,1.1,.85,.95,2],[0,1.5,0,.9,.75,.8,1]].forEach(([x,y,z,a,b,c,k])=>mesh(SPHL,M(cs[k],.85),[x,y,z],[a,b,c],g));g.scale.setScalar(s);return g}
function lowRock(s){const g=new THREE.Group();mesh(SPHL,M('#9aa5b8',.9),[0,.8,0],[2,1.3,1.7],g);mesh(SPHL,M('#7e8aa0',.9),[1.5,.45,.3],[.9,.6,.8],g);mesh(SPHL,M('#6fbf5a',.9),[.2,1.9,.1],[1,.25,.8],g);g.scale.setScalar(s);return g}

function scenery(w,seed,free,cx=4.5,cz=-6){
  const S=w.scene,rnd=rng(seed*7+3);
  for(let i=0;i<12;i++){const a=i/12*PI*2+rnd()*.4,R=46+rnd()*10,s=9+rnd()*8;
    const h=mesh(SPH,M(['#6cc94a','#5fbf44','#72d04e'][i%3],.95,0,{clearcoat:0}),[cx+Math.cos(a)*R,-s*.5,cz+Math.sin(a)*R],[s*1.5,s,s*1.3],S);h.castShadow=false;h.receiveShadow=false}
  let n=0,k=0;const tc=['#3fae3a','#35a04a','#4bb83d'];
  while(n<20&&k++<700){const x=cx-34+rnd()*72,z=cz-34+rnd()*60;if(!free(x,z,5.2))continue;
    const tr=makeTree(1.1+rnd()*1.1,tc[n%3]);tr.position.set(x,0,z);tr.rotation.y=rnd()*6;if(Math.hypot(x-cx,z-cz)>19)noShadow(tr);S.add(tr);n++}
  n=0;k=0;
  while(n<14&&k++<500){const x=cx-26+rnd()*56,z=cz-26+rnd()*48;if(!free(x,z,3.4))continue;
    const o=n%4===3?lowRock(.8+rnd()*.5):lowBush(.8+rnd()*.5);o.position.set(x,0,z);o.rotation.y=rnd()*6;noShadow(o);S.add(o);n++}
  n=0;k=0;const fc=['#ff7ab0','#ffd23f','#ffffff','#b58cff','#ff8a5c'];
  while(n<40&&k++<900){const x=cx-20+rnd()*44,z=cz-22+rnd()*40;if(!free(x,z,1.9))continue;
    const f=lowFlower(fc[n%5],1.1+rnd()*.5);f.position.set(x,0,z);f.rotation.y=rnd()*6;noShadow(f);S.add(f);n++}
  w.o.clouds=[];for(let i=0;i<7;i++){const c=makeCloud(1.5+rnd()*1.2);c.position.set(cx-30+i*10+rnd()*4,13+rnd()*5,cz-24-rnd()*20);c.userData.x0=c.position.x;S.add(c);w.o.clouds.push(c)}
}
const drift=(w,t)=>w.o.clouds&&w.o.clouds.forEach((c,i)=>c.position.x=c.userData.x0+t*.15*(1+i%3));
const sunAt=(w,x,z)=>{w.sun.target.position.set(x,0,z);w.sun.position.set(x-6,13,z+10);w.sun.target.updateMatrixWorld()};
function base(w,seed,free){
  meadow(w,{seed,hills:false,trees:false,flowers:0,clouds:0});lights(w,{pos:[-6,13,10]});w.scene.add(w.sun.target);
  Object.assign(w.sun.shadow.camera,{left:-16,right:16,top:14,bottom:-14});w.sun.shadow.camera.updateProjectionMatrix();
  scenery(w,seed,free);}
function pam(w,x,z,s=1.15,psi=PI,o={}){const P=makePamuk(o);P.root.position.set(x,0,z);P.root.scale.setScalar(s);P.root.rotation.y=psi;w.scene.add(P.root);return P}
function tos(w,x,z,s=1.1,psi=PI){const K=makeTospik();K.root.position.set(x,0,z);K.root.scale.setScalar(s);K.root.rotation.y=psi;w.scene.add(K.root);return K}

// ---------------- 3D nesneler ----------------
const ARROW=(()=>{const s=new THREE.Shape();s.moveTo(-1.25,-.42);s.lineTo(.35,-.42);s.lineTo(.35,-.95);s.lineTo(1.55,0);s.lineTo(.35,.95);s.lineTo(.35,.42);s.lineTo(-1.25,.42);s.closePath();
  const g=new THREE.ExtrudeGeometry(s,{depth:.22,bevelEnabled:true,bevelThickness:.06,bevelSize:.07,bevelSegments:2});g.translate(0,0,-.11);return g})();
const KCOL={R:CR,L:CL,F:CF};
const KROT={R:0,L:PI,F:PI/2};
function board(g,kind,y,s=1){const grp=new THREE.Group();
  const bk=mesh(ARROW,M('#ffffff',.5),[0,0,-.03],[1.13,1.13,1],grp),ar=mesh(ARROW,M(KCOL[kind],.4,0,{clearcoat:1,clearcoatRoughness:.15}),[0,0,.12],[1,1,1],grp);
  grp.rotation.z=KROT[kind];const h=new THREE.Group();h.add(grp);h.position.y=y;h.scale.setScalar(s);g.add(h);return h}
function sign(S,x,z,ry,kind,s=1){const g=new THREE.Group();
  mesh(new THREE.CylinderGeometry(.13,.17,3.6,12),M('#8a5a2b',.8),[0,1.8,0],[1,1,1],g);
  mesh(SPHL,M('#8a5a2b',.8),[0,3.62,0],[.2,.2,.2],g);
  const b=board(g,kind,3.55,s);b.position.z=.05;
  g.position.set(x,0,z);g.rotation.y=ry;S.add(g);return {g,b}}
function hookSign(w,x,z,s=1.5){const S=w.scene,g=new THREE.Group();
  mesh(new THREE.CylinderGeometry(.16,.22,8.2,12),M('#8a5a2b',.8),[0,4.1,0],[1,1,1],g);
  const br=board(g,'R',6.3,1.5),bl=board(g,'L',3.9,1.5);br.position.z=.1;bl.position.z=.1;
  g.position.set(x,0,z);S.add(g);return {g,br,bl}}
function chest(S,x,z){const g=new THREE.Group(),wood=M('#b9732f',.7),dark=M('#7d4a1d',.8),gold=M('#ffd23f',.3,.6,{emissive:'#a87d00',emissiveIntensity:.3});
  mesh(RB(2.5,1.25,1.7,.1),wood,[0,.62,0],[1,1,1],g);
  for(const sx of[-.85,.85])mesh(RB(.2,1.3,1.78,.05),dark,[sx,.63,0],[1,1,1],g);
  mesh(RB(2.54,.16,1.74,.04),dark,[0,1.2,0],[1,1,1],g);
  for(const sx of[-1.18,1.18])for(const sz of[-.78,.78])mesh(RB(.2,.3,.2,.04),gold,[sx,1.05,sz],[1,1,1],g);
  const lid=new THREE.Group();lid.position.set(0,1.25,-.85);g.add(lid);
  const cy=new THREE.Mesh(new THREE.CylinderGeometry(.86,.86,2.5,24,1,false,0,PI),wood);cy.rotation.z=PI/2;cy.position.z=.85;cy.castShadow=true;cy.receiveShadow=true;lid.add(cy);
  mesh(RB(2.5,.06,1.72,.02),dark,[0,0,.85],[1,1,1],lid);
  for(const sx of[-.85,.85]){const bd=new THREE.Mesh(new THREE.CylinderGeometry(.9,.9,.2,24,1,false,0,PI),dark);bd.rotation.z=PI/2;bd.position.set(sx,0,.85);lid.add(bd)}
  mesh(SPHL,gold,[0,-.1,1.72],[.2,.25,.12],lid);
  const coins=new THREE.Group();coins.position.y=1.12;g.add(coins);
  for(const [x,z,r] of [[0,0,1],[-.6,.1,.7],[.6,-.1,.75]])mesh(SPHL,gold,[x,.0,z],[r*.9,.2*r+.05,r*.55],coins);
  g.position.set(x,0,z);S.add(g);
  return {g,lid,coins,setOpen(k){lid.rotation.x=-1.95*k;coins.visible=true}}}
function flag(S,x,z){const g=new THREE.Group();mesh(new THREE.CylinderGeometry(.07,.09,3.6,8),M('#ffffff',.5),[0,1.8,0],[1,1,1],g);
  const sh=new THREE.Shape();sh.moveTo(0,0);sh.lineTo(1.7,.6);sh.lineTo(0,1.25);sh.closePath();
  const f=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:.06,bevelEnabled:false}),M('#ff4d6d',.5));f.position.set(.05,2.3,0);f.castShadow=true;g.add(f);
  g.position.set(x,0,z);S.add(g);return g}

const BX0=2.8,BX1=6.6,BZ=-2,BW=2.7,by=u=>.05+.52*Math.sin(PI*clamp(u));
const gy=(x,z)=>(x>BX0&&x<BX1&&Math.abs(z-BZ)<BW/2)?by((x-BX0)/(BX1-BX0))+.07:0;
function routeWorld(w){const S=w.scene,W={};
  const sand=M('#ecc98a',.95,0,{clearcoat:0}),sand2=M('#d9b274',.95,0,{clearcoat:0}),wood=M('#b9792f',.75),wood2=M('#8a5a2b',.8);
  const slab=(x0,x1,z0,z1)=>{const m=mesh(RB(x1-x0,.14,z1-z0,.05),sand,[(x0+x1)/2,.05,(z0+z1)/2],[1,1,1],S);m.castShadow=false};
  slab(-1.4,1.4,-3.4,9.8);slab(-1.4,3.0,-3.4,-.6);slab(6.4,10.4,-3.4,-.6);slab(7.6,10.4,-16.0,-.6);
  const wm=new THREE.MeshStandardMaterial({color:'#4fbfff',roughness:.18,metalness:0,emissive:'#2a9bf0',emissiveIntensity:.22});
  const water=new THREE.Mesh(new THREE.PlaneGeometry(3.4,70),wm);water.rotation.x=-PI/2;water.position.set(4.7,.04,-8);water.receiveShadow=true;S.add(water);
  for(const bx of[2.95,6.45]){const b=mesh(RB(.4,.12,70,.04),sand2,[bx,.04,-8],[1,1,1],S);b.castShadow=false}
  W.foam=[];for(let i=0;i<16;i++){const f=mesh(SPHL,M('#ffffff',.6,0,{clearcoat:0}),[4.7+(((i*37)%10)/10-.5)*2.4,.08,0],[.34,.05,.2],S);f.castShadow=false;f.userData={ph:i*2.9,sp:1.0+(i%4)*.25};W.foam.push(f)}
  // kopru
  const N=11;for(let i=0;i<N;i++){const u=(i+.5)/N,x=lerp(BX0,BX1,u),sl=.52*PI*Math.cos(PI*u)/(BX1-BX0);
    const p=mesh(RB((BX1-BX0)/N*.92,.14,BW,.04),i%2?wood:wood2,[x,by(u),BZ],[1,1,1],S);p.rotation.z=Math.atan(sl)}
  for(const sz of[-1,1]){const pts=[];for(let i=0;i<=10;i++){const u=i/10;pts.push(V3(lerp(BX0,BX1,u),by(u)+1.08,BZ+sz*(BW/2-.12)))}
    const tube=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),24,.07,6,false),wood2);tube.castShadow=true;S.add(tube);
    for(const u of[0,.25,.5,.75,1])mesh(new THREE.CylinderGeometry(.09,.09,1.1,8),wood2,[lerp(BX0,BX1,u),by(u)+.6,BZ+sz*(BW/2-.12)],[1,1,1],S)}
  // tabelalar
  W.sR=sign(S,-2.8,.1,0,'R');W.sL=sign(S,11.3,.5,-PI/2,'L');W.sF=sign(S,13.0,-6.6,0,'F',.85);
  // hazine
  W.chest=chest(S,CH[0],CH[1]);
  const tr=makeTree(2.5,'#2f9d3f');tr.position.set(TR[0],0,TR[1]);S.add(tr);
  for(const [x,z,s] of[[6.2,-17.4,1.1],[12.6,-15.4,.9]]){const b=lowBush(s);b.position.set(x,0,z);S.add(b)}
  W.flag=flag(S,-3.6,6.2);
  return W}
function animRoute(w,t){const W=w.o.wd;if(!W)return;W.foam.forEach(f=>{const u=(t*f.userData.sp+f.userData.ph)%44;f.position.z=-22+u})}

// ---------------- hareket ----------------
function mkState(start,ops){return t=>{let [x,z,psi]=start,walk=0;
  for(const o of ops){if(t<=o.t0)break;const u=clamp((t-o.t0)/Math.max(.001,o.t1-o.t0));
    if(o.k==='walk'){const e=lerp(u,sstep(0,1,u),.5);x=lerp(x,o.to[0],e);z=lerp(z,o.to[1],e);if(u<1){walk=1;break}}
    else{psi=lerp(psi,o.to,sstep(0,1,u));if(u<1)break}}
  return {x,z,psi,walk}}}
function placeP(P,t,s){P.root.position.set(s.x,0,s.z);P.root.rotation.y=s.psi;return (s.walk?Math.abs(Math.sin(t*7))*.4:0)+gy(s.x,s.z)}
function follow(w,t,st,o={}){const D=o.d??12.8,H=o.h??5.4,ah=o.ahead??2.5,lag=o.lag??.4,a=st(Math.max(0,t-lag)),fx=Math.sin(a.psi),fz=Math.cos(a.psi);
  w.cam.position.set(a.x-fx*D+Math.sin(t*.6)*.05,H+Math.sin(t*.8)*.04,a.z-fz*D);w.cam.lookAt(a.x+fx*ah,2.4,a.z+fz*ah);w.cam.fov=o.fov??36;w.cam.updateProjectionMatrix();sunAt(w,a.x,a.z)}
const raise=(t,a,b)=>sstep(a,a+.35,t)*(1-sstep(b-.3,b,t));
const ARM=(k,lo=.35,hi=2.55)=>lerp(lo,hi,k);

// ---------------- 2D bindirme ----------------
function arrow2d(g,x,y,s,dir,fill,stroke='#fff'){g.save();g.translate(x,y);g.rotate({R:0,L:PI,F:-PI/2}[dir]);g.scale(s,s);
  g.beginPath();g.moveTo(-1,-.34);g.lineTo(.15,-.34);g.lineTo(.15,-.8);g.lineTo(1.1,0);g.lineTo(.15,.8);g.lineTo(.15,.34);g.lineTo(-1,.34);g.closePath();
  g.lineJoin='round';g.lineWidth=.24;g.strokeStyle=stroke;g.stroke();g.fillStyle=fill;g.fill();g.restore()}
function chip(g,key,x,y,k=1,size=62){if(k<.02)return;const [txt,col]=WORD[key];g.save();g.translate(x,y);g.scale(k,k);
  g.font='bold '+size+'px "DejaVu Sans",Arial,sans-serif';const tw=g.measureText(txt).width,aw=size*1.25,Wd=tw+aw+size*.9,Hd=size*1.6;
  RR(g,0,0,Wd,Hd,Hd/2,'rgba(255,255,255,.96)',col,9);
  const ax=key==='R'?(Wd/2-size*.4-aw/2):(-Wd/2+size*.4+aw/2),tx=key==='R'?(-Wd/2+size*.4+tw/2):(Wd/2-size*.4-tw/2);
  arrow2d(g,ax,0,size*.5,key,col);T(g,txt,tx,4,size,col,'#fff',0);g.restore()}
function plate(g,w,txt,k,col='#7A55C8',y=94,size=62,px=null){if(k<.02)return;g.save();g.translate(px??w.W/2,y);g.scale(k,k);g.font='bold '+size+'px "DejaVu Sans",Arial,sans-serif';
  const tw=g.measureText(txt).width+90;RR(g,0,0,tw,size+36,(size+36)/2,'rgba(255,255,255,.93)',col,9);T(g,txt,0,4,size,col,'#fff',0);g.restore()}
function badge(g,x,y,r,col,txt,k=1){if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=col;g.fill();g.lineWidth=12;g.strokeStyle='#fff';g.stroke();T(g,txt,0,6,r*1.35,'#fff','rgba(0,0,0,.25)',10);g.restore()}
function arrowCard(g,key,x,y,cw,ch,k,state=0){if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.globalAlpha=state===2?.5:1;const col=KCOL[key];
  RR(g,0,0,cw,ch,38,state===1?'#d9ffe3':'#ffffff',state===1?'#2EC27E':col,state===1?14:8);arrow2d(g,0,0,ch*.3,key,col);g.restore()}
function seqBoard(g,w,n,tn,t){const seq=['F','R','L','F'],cx=w.W-230,y=62;RR(g,cx,y,372,94,47,'rgba(255,255,255,.9)','#7A55C8',6);
  seq.forEach((k,i)=>{const ix=cx-126+i*84,done=i<n,now=i===n,sc=done&&i===n-1&&tn!=null?1+.25*Math.max(0,1-(t-tn)*2.2):1;
    g.save();g.translate(ix,y);g.scale(sc,sc);g.beginPath();g.arc(0,0,33,0,7);g.fillStyle=done?KCOL[k]:(now?'#fff6c8':'#e8ebf2');g.fill();g.lineWidth=now?7:3;g.strokeStyle=now?'#ffb800':'#c9d0de';g.stroke();
    arrow2d(g,0,0,17,k,done?'#ffffff':(now?KCOL[k]:'#b8c0d0'),done?KCOL[k]:'#fff');g.restore()})}
function dots3(g,t,t0,x,y,col='#7A55C8'){if(t<t0)return;for(let i=0;i<3;i++){g.beginPath();g.arc(x-50+i*50,y,15,0,7);g.fillStyle=Math.floor((t-t0)/.55)%4>i?col:'#ffffff';g.fill();g.lineWidth=3;g.strokeStyle=col;g.stroke()}}
function sparkle(S,n,seed){const a=[],rnd=rng(seed);for(let i=0;i<n;i++){const s=makeStar(['#ffd23f','#fff3a0','#ff9ec7','#8fe3ff'][i%4],.16+rnd()*.1);s.visible=false;S.add(s);a.push(s)}return a}
function sparkAround(a,t,cx,cy,cz,r,k){a.forEach((s,i)=>{s.visible=k>.05;if(k>.05){const an=t*1.1+i*PI*2/a.length;s.position.set(cx+Math.cos(an)*r*(.8+.2*Math.sin(i)),cy+Math.sin(an*1.7+i)*.9,cz+Math.sin(an)*r*.5);s.rotation.set(t*1.3+i,t+i*.4,0);s.scale.setScalar(Math.max(.01,k)*(.14+.07*Math.sin(t*5+i)))}})}

// ---------------- sahneler ----------------
export const scenes={
 // 0: kanca: hangisi sag, hangisi sol
 s0:{build(w){base(w,5,freeCenter);w.o.hs=hookSign(w,3.6,-5);w.o.P=pam(w,-2.6,3.4,1.05,PI)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;drift(w,t);
   const kR=raise(t,cu[1]-.1,cu[2]-.1),kL=raise(t,cu[3]-.1,cu[4]+.5);
   P.pose({t,hop:bounce(t,cu[1]-.1,.5,.25)+bounce(t,cu[3]-.1,.5,.25),mouth:mouthAmt(t,cu,ln),armA:[ARM(kR),ARM(kL)],tilt:.0});
   const pr=1+.18*Math.max(0,Math.sin(Math.min(1,(t-cu[1])/.8)*PI))*(t>cu[1]&&t<cu[2]?1:0),pl=1+.18*Math.max(0,Math.sin(Math.min(1,(t-cu[3])/.8)*PI))*(t>cu[3]&&t<cu[4]?1:0);
   o.hs.br.scale.setScalar(1.5*pr);o.hs.bl.scale.setScalar(1.5*pl);
   camKeys(w,t,[{t:0,p:[.4,3.4,13],l:[.4,3.6,-2],f:44},{t:dur,p:[1.2,3.4,12],l:[.8,3.6,-2],f:44}]);
   const k=pop(t,.05,.6);w.g.save();w.g.translate(w.W/2,100);w.g.scale(k,k);RT(w.g,'Sağ mı? Sol mu?',0,0,100,RAINBOW,16);w.g.restore();
   if(t>=cu[1]&&t<cu[2]+.2){const [x,y]=tipPos(w,P,0);chip(w.g,'R',clamp(x+120,190,w.W-190),clamp(y+50,170,w.H-80),pop(t,cu[1],.45))}
   if(t>=cu[3]&&t<cu[5]-.2){const [x,y]=tipPos(w,P,1);chip(w.g,'L',clamp(x-120,190,w.W-190),clamp(y+50,170,w.H-80),pop(t,cu[3],.45))}}},

 // 1a: sen de yap: sag el, sol el kaldir
 s1a:{build(w){base(w,9,freeCenter);const S=w.scene;
   for(const [x,key] of[[3.8,'R'],[-3.8,'L']]){mesh(new THREE.CylinderGeometry(1.95,2.05,.22,40),M(KCOL[key],.5,0,{clearcoat:0}),[x,.11,-1.2],[1,1,1],S).castShadow=false;
     const a=mesh(ARROW,M('#ffffff',.5),[x,.34,-1.2],[.85,.85,.85],S);a.rotation.x=-PI/2;a.rotation.z=key==='L'?PI:0;a.castShadow=false}
   w.o.P=pam(w,0,-1.2,1.2,PI)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;drift(w,t);
   const kR=raise(t,cu[0]+ln[0]-.1,cu[1]-.05),kL=raise(t,cu[1]+ln[1]-.1,dur-.02);
   P.root.position.x=0;P.pose({t,hop:0,mouth:mouthAmt(t,cu,ln),armA:[ARM(kR),ARM(kL)],squash:.0});
   camKeys(w,t,[{t:0,p:[0,4.2,10.8],l:[0,2.4,-1.2],f:42},{t:dur,p:[0,3.9,10.0],l:[0,2.4,-1.2],f:42}]);
   plate(w.g,w,'Sen de yap!',pop(t,.2,.5),'#2f9a7d',66,50,270);
   if(kR>.15){const [px,py]=tipPos(w,P,0);chip(w.g,'R',clamp(px+130,190,w.W-190),clamp(py+60,170,w.H-90),pop(t,cu[0]+ln[0],.4)*Math.min(1,kR*3))}
   if(kL>.15){const [px,py]=tipPos(w,P,1);chip(w.g,'L',clamp(px-130,190,w.W-190),clamp(py+60,170,w.H-90),pop(t,cu[1]+ln[1],.4)*Math.min(1,kL*3))}}},

 // 1b: zipla: saga, sola (ayri sahne, farkli kamera/manzara)
 s1b:{build(w){base(w,10,freeCenter);const S=w.scene;
   for(const [x,key] of[[3.8,'R'],[-3.8,'L']]){mesh(new THREE.CylinderGeometry(1.95,2.05,.22,40),M(KCOL[key],.5,0,{clearcoat:0}),[x,.11,-1.2],[1,1,1],S).castShadow=false;
     const a=mesh(ARROW,M('#ffffff',.5),[x,.34,-1.2],[.85,.85,.85],S);a.rotation.x=-PI/2;a.rotation.z=key==='L'?PI:0;a.castShadow=false}
   w.o.P=pam(w,0,-1.2,1.2,PI)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;drift(w,t);
   const j1=sstep(cu[1]-.2,cu[1]+.45,t),j2=sstep(cu[3]-.2,cu[3]+.45,t),x=j2>0?lerp(3.8,-3.8,j2):lerp(0,3.8,j1);
   const hop=bounce(t,cu[1]-.2,.65,2.0)+bounce(t,cu[3]-.2,.65,2.0)+bounce(t,cu[4]+ln[4]*.2,.5,.5);
   P.root.position.x=x;P.pose({t,hop,mouth:mouthAmt(t,cu,ln),armA:t>cu[4]?[2.5,2.5]:[ARM(0),ARM(0)],squash:.0});
   camKeys(w,t,[{t:0,p:[0,5.2,12.6],l:[0,2.2,-1.2],f:44},{t:dur,p:[0,4.6,11.6],l:[0,2.2,-1.2],f:44}]);
   plate(w.g,w,'Zıpla!',pop(t,.2,.5),'#2f9a7d',66,50,270);
   if(t>=cu[0]&&t<cu[2]){const [px,py]=scr(w,V3(3.8,.4,-.2));chip(w.g,'R',px,py+70,pop(t,cu[0],.4))}
   if(t>=cu[2]){const [px,py]=scr(w,V3(-3.8,.4,-.2));chip(w.g,'L',px,py+70,pop(t,cu[2],.4))}}},

 // 2: kus bakisi harita
 s2:{build(w){base(w,11,freeRoute);w.o.wd=routeWorld(w);w.o.P=pam(w,0,8,1.4,PI);w.o.dots=[];
   const segs=[[P0,P1,1],[P1,P2,2],[P2,P3,3]];
   for(const [a,b,si] of segs){const L=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.round(L/.9);for(let j=1;j<=n;j++){const u=j/n,
      d=mesh(SPHL,M('#ffd23f',.3,0,{emissive:'#ffb300',emissiveIntensity:.5,clearcoat:0}),[lerp(a[0],b[0],u),.45+(si===2?by((lerp(a[0],b[0],u)-BX0)/(BX1-BX0))*(lerp(a[0],b[0],u)>BX0&&lerp(a[0],b[0],u)<BX1?1:0):0),lerp(a[1],b[1],u)],[.5,.5,.5],w.scene);
      d.castShadow=false;d.userData={si,u,j,n};d.visible=false;w.o.dots.push(d)}}},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;drift(w,t);animRoute(w,t);const k=sstep(0,dur,t);
   w.cam.position.set(4.5,lerp(40,35,k),lerp(25,21,k));w.cam.lookAt(4.5,0,-5);w.cam.fov=40;w.cam.updateProjectionMatrix();sunAt(w,4.5,-4);
   P.pose({t,hop:0,mouth:mouthAmt(t,cu,ln),armA:[.35,ARM(sstep(cu[0]-.2,cu[0]+.3,t)*(1-sstep(cu[1]-.1,cu[1]+.2,t)))]});
   o.dots.forEach(d=>{const {si,u,j,n}=d.userData,t0=cu[si]+.15+(j/n)*ln[si]*.85,kk=pop(t,t0,.3);d.visible=kk>.02;d.scale.setScalar(Math.max(.01,.5*kk))});
   const ch=o.wd.chest;ch.g.scale.setScalar(1+.04*Math.sin(t*3));
   const kk=[pop(t,cu[1],.45),pop(t,cu[2],.45),pop(t,cu[3],.45)];
   {const [x,y]=scr(w,V3(-5.6,.5,3.5));chip(w.g,'F',Math.max(150,x),y,kk[0])}
   {const [x,y]=scr(w,V3(-5.6,.5,-2));chip(w.g,'R',Math.max(150,x),y,kk[1])}
   {const [x,y]=scr(w,V3(13.4,.5,-2));chip(w.g,'L',Math.min(w.W-150,x),y,kk[2])}
   if(t>=cu[4]){const [x,y]=scr(w,V3(CH[0],2.4,CH[1]));const k4=pop(t,cu[4],.5);w.g.save();w.g.translate(clamp(x+190,170,w.W-170),clamp(y+30,150,w.H-100));w.g.scale(k4,k4);RR(w.g,0,0,290,82,41,'rgba(255,255,255,.95)','#d98300',9);T(w.g,'HAZİNE!',0,4,52,'#d98300','#fff',0);w.g.restore()}
   plate(w.g,w,'Hazine haritası',pop(t,.15,.5),'#d98300',90,56)}},

 // 3: yolculuk 1: ileri, tabela, saga don
 s3:{build(w){base(w,13,freeRoute);w.o.wd=routeWorld(w);w.o.wd.sL.g.visible=false;w.o.P=pam(w,0,8,1.2,PI)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;drift(w,t);animRoute(w,t);
   if(!o.st)o.st=mkState([P0[0],P0[1],PI],[{k:'walk',to:P1,t0:.5,t1:cu[1]-.05},{k:'turn',to:PI/2,t0:cu[3]+.45,t1:cu[3]+1.25}]);
   const s=o.st(t),hop=placeP(P,t,s),kA=sstep(cu[3]-.05,cu[3]+.4,t);
   P.pose({t,hop,mouth:mouthAmt(t,cu,ln),armA:[ARM(kA,.35,1.6),.35]});
   follow(w,t,o.st);
   const pu=1+.2*Math.max(0,Math.sin(clamp((t-cu[2])/.9,0,1)*PI));o.wd.sR.b.scale.setScalar(pu);o.wd.sR.g.visible=t<cu[3]+1.2;
   const n=t<cu[1]?0:(t<cu[4]?1:2);seqBoard(w.g,w,n===2?2:(t>=cu[1]?1:0),n===0?null:(n===1?cu[1]:cu[4]),t);
   if(t<cu[1])chip(w.g,'F',w.W/2,w.H-70,pop(t,.3,.45));
   if(t>=cu[2]&&t<cu[3])chip(w.g,'R',w.W/2,w.H-70,pop(t,cu[2],.45));
   if(t>=cu[3])chip(w.g,'R',w.W/2,w.H-70,1+.08*Math.sin(t*6))}},

 // 4: yolculuk 2: kopru, tabela, sola don
 s4:{build(w){base(w,15,freeRoute);w.o.wd=routeWorld(w);w.o.wd.sR.g.visible=false;w.o.P=pam(w,0,-2,1.2,PI/2)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;drift(w,t);animRoute(w,t);
   if(!o.st)o.st=mkState([P1[0],P1[1],PI/2],[{k:'walk',to:P2,t0:.5,t1:cu[1]-.05},{k:'turn',to:PI,t0:cu[3]+.45,t1:cu[3]+1.25}]);
   const s=o.st(t),hop=placeP(P,t,s),kA=sstep(cu[3]-.05,cu[3]+.4,t);
   P.pose({t,hop,mouth:mouthAmt(t,cu,ln),armA:[.35,ARM(kA,.35,1.6)]});
   follow(w,t,o.st);
   const pu=1+.2*Math.max(0,Math.sin(clamp((t-cu[2])/.9,0,1)*PI));o.wd.sL.b.scale.setScalar(pu);o.wd.sL.g.visible=t<cu[3]+1.2;
   seqBoard(w.g,w,t>=cu[1]?2:1,t>=cu[1]?cu[1]:null,t);
   if(t<cu[1])chip(w.g,'F',w.W/2,w.H-70,pop(t,.3,.45));
   if(t>=cu[2]&&t<cu[3])chip(w.g,'L',w.W/2,w.H-70,pop(t,cu[2],.45));
   if(t>=cu[3])chip(w.g,'L',w.W/2,w.H-70,1+.08*Math.sin(t*6))}},

 // 5: yolculuk 3: ileri, agac, sandik, yildizlar
 s5:{build(w){base(w,19,freeRoute);w.o.wd=routeWorld(w);w.o.wd.sR.g.visible=false;w.o.wd.sL.g.visible=false;w.o.P=pam(w,9,-2,1.2,PI);w.o.K=tos(w,TR[0]+.4,TR[1]+1.5,1.0,-PI/2+.3);w.o.K.root.visible=false;
   w.o.stars=[0,1,2].map(i=>{const s=makeStar('#ffd23f',.8);s.visible=false;w.scene.add(s);return s});w.o.sp=sparkle(w.scene,10,5)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K,ch=o.wd.chest;drift(w,t);animRoute(w,t);
   if(!o.st)o.st=mkState([P2[0],P2[1],PI],[{k:'walk',to:P3,t0:.5,t1:cu[1]+1.9},{k:'turn',to:3*PI/4,t0:cu[2]+.1,t1:cu[2]+.7},{k:'walk',to:[7.0,-14.4],t0:cu[2]+.7,t1:cu[2]+1.6}]);
   o.wd.sF.g.visible=t<cu[2]-.6;
   const s=o.st(t),hop0=placeP(P,t,s),cel=t>=cu[2];
   const hop=hop0+(cel?bounce(t,cu[2]+.05,.5,1.0)+(t>cu[2]+.9?Math.abs(Math.sin((t-cu[2]-.9)*4))*.25:0):0);
   const kOp=sstep(cu[3]-.35,cu[3]+.8,t);ch.setOpen(kOp);
   P.root.rotation.y=s.psi+(cel?sstep(cu[2]+.2,cu[2]+.8,t)*.0:0);
   P.pose({t,hop,mouth:mouthAmt(t,cu,ln),armA:cel?[2.5,2.5]:null});
   K.root.visible=t>=cu[2]+.15;if(K.root.visible){const k=pop(t,cu[2]+.15,.5);K.root.scale.setScalar(Math.max(.01,k));K.pose({t,hop:bounce(t,cu[2]+.5,.5,.6)+Math.abs(Math.sin(t*4))*.1,mouth:.5,look:-.3})}
   const orb=sstep(cu[2]-.4,cu[2]+1.2,t);
   const a=o.st(Math.max(0,t-.4)),fx=Math.sin(a.psi),fz=Math.cos(a.psi);
   const cx0=a.x-fx*12.8,cz0=a.z-fz*12.8;
   w.cam.position.set(lerp(cx0,16.8,orb),lerp(5.4,5.4,orb),lerp(cz0,-3.2,orb));w.cam.lookAt(lerp(a.x+fx*2.5,9.0,orb),lerp(2.4,2.4,orb),lerp(a.z+fz*2.5,-14.8,orb));w.cam.fov=36;w.cam.updateProjectionMatrix();sunAt(w,a.x,a.z-3);
   o.stars.forEach((st,i)=>{const t0=cu[4+i],k=pop(t,t0,.5);st.visible=k>.02;st.scale.setScalar(Math.max(.01,k)*.85);
     st.position.set(CH[0]+[-1.9,0,1.9][i],lerp(1.8,[3.5,4.2,3.5][i],sstep(t0,t0+.6,t))+.15*Math.sin(t*3+i),CH[1]+.2);st.rotation.set(0,t*1.4+i,Math.sin(t*2+i)*.15)});
   sparkAround(o.sp,t,CH[0],2.6,CH[1],2.6,sstep(cu[3],cu[3]+.8,t));
   seqBoard(w.g,w,t>=cu[2]?4:3,t>=cu[2]?cu[2]:null,t);
   if(t<cu[2])chip(w.g,'F',w.W/2,w.H-70,pop(t,.3,.45));
   const c=[4,5,6].filter(i=>t>=cu[i]).length;if(c>0)badge(w.g,w.W-150,190,88,'#FFB300',String(c),pop(t,cu[3+c],.4));
   if(t>=cu[2]&&t<cu[3]){const k=pop(t,cu[2],.5);w.g.save();w.g.translate(w.W/2,w.H-80);w.g.scale(k,k);RR(w.g,0,0,520,92,46,'rgba(255,255,255,.95)','#d98300',9);T(w.g,'Hazine sandığı!',0,4,52,'#d98300','#fff',0);w.g.restore()}}},

 // 6: quiz 1: sandik sagda mi solda mi
 s6:{build(w){base(w,23,freeCenter);const S=w.scene,sand=M('#ecc98a',.95,0,{clearcoat:0});
   const slab=(x0,x1,z0,z1)=>{mesh(RB(x1-x0,.14,z1-z0,.05),sand,[(x0+x1)/2,.05,(z0+z1)/2],[1,1,1],S).castShadow=false};
   slab(-1.4,1.4,-5.4,9);slab(-12,12,-5.4,-2.6);
   w.o.ch=chest(S,10.2,-4.0);w.o.rk=lowRock(1.5);w.o.rk.position.set(-10.6,0,-4.2);S.add(w.o.rk);
   const ff=[[-9.4,-6.4,'#ff7ab0'],[-11.8,-6.0,'#ffd23f'],[-12.6,-3.0,'#b58cff'],[-9.0,-2.2,'#ffffff']];ff.forEach(([x,z,c])=>{const f=lowFlower(c,1.4);f.position.set(x,0,z);S.add(f)});
   w.o.P=pam(w,0,1.0,1.15,PI);w.o.sp=sparkle(S,8,9)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P;drift(w,t);
   if(!o.st)o.st=mkState([0,1.0,PI],[{k:'walk',to:[0,-4],t0:cu[3]+.15,t1:cu[3]+1.6},{k:'turn',to:PI/2,t0:cu[3]+1.65,t1:cu[3]+2.3},{k:'walk',to:[4.6,-4],t0:cu[3]+2.35,t1:cu[3]+4.0}]);
   const s=o.st(t),hop=placeP(P,t,s),ans=t>=cu[3];
   P.pose({t,hop,mouth:mouthAmt(t,cu,ln),armA:[ARM(sstep(cu[3]+1.6,cu[3]+2.1,t),.35,1.6),.35]});
   o.ch.setOpen(sstep(cu[3]+2.2,cu[3]+3.4,t)*.85);sparkAround(o.sp,t,10.2,2.4,-4,2.4,sstep(cu[3]+2.2,cu[3]+3.4,t));
   camKeys(w,t,[{t:0,p:[0,5.2,14.5],l:[0,2.6,-3],f:42},{t:dur,p:[.6,5.0,13.2],l:[.8,2.5,-3],f:42}]);
   if(t<cu[2])plate(w.g,w,'Soru zamanı!',pop(t,.2,.5),'#d98300',92,58);
   const kc=pop(t,cu[2]+.2,.5);
   if(kc>.02){const good=ans;arrowCard(w.g,'L',w.W/2-200,150,330,190,kc,good?2:0);arrowCard(w.g,'R',w.W/2+200,150,330,190,kc*(good?1+.06*Math.sin(t*8):1),good?1:0)}
   if(t>=cu[2]+.2&&!ans)dots3(w.g,t,cu[2]+.5,w.W/2,w.H-50);
   if(ans&&t<cu[4]+ln[4]+.5){const [x,y]=scr(w,V3(10.2,4.6,-4));w.g.save();w.g.translate(Math.min(w.W-150,x),y);w.g.scale(pop(t,cu[3],.4),pop(t,cu[3],.4));T(w.g,'SAĞ',0,0,70,CR,'#fff',14);w.g.restore()}}},

 // 7: quiz 2: hangi ok sagi gosteriyor
 s7:{build(w){base(w,27,freeCenter);w.o.P=pam(w,-3.4,0,1.15,PI);w.o.K=tos(w,3.6,.4,1.05,PI)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K;drift(w,t);const ans=t>=cu[2];
   P.pose({t,hop:bounce(t,cu[0],.4,.3)+(ans?bounce(t,cu[2]+.6,.5,.6):0),mouth:mouthAmt(t,cu,ln),armA:[ARM(ans?sstep(cu[2]+.3,cu[2]+.8,t):0,.35,1.6),.35]});
   K.pose({t,hop:ans?bounce(t,cu[2]+.5,.5,.5):0,mouth:ans?.5:0,look:0});
   camKeys(w,t,[{t:0,p:[0,3.0,13.5],l:[0,4.7,0],f:42},{t:dur,p:[.3,3.1,12.8],l:[0,4.7,0],f:42}]);
   if(t<cu[1])plate(w.g,w,'Bir soru daha!',pop(t,.2,.5),'#d98300',92,58);
   const kc=pop(t,cu[1]+.2,.5);
   if(kc>.02){const ord=['L','F','R'];ord.forEach((key,i)=>{const good=ans&&key==='R',dim=ans&&!good;arrowCard(w.g,key,w.W/2+(i-1)*310,165,270,200,kc*(good?1+.07*Math.sin(t*8):1),good?1:(dim?2:0))})}
   if(t>=cu[1]+.2&&!ans)dots3(w.g,t,cu[1]+.6,w.W/2,w.H-50);
   if(ans){const k=pop(t,cu[2],.45);chip(w.g,'R',w.W/2,w.H-70,k)}}},

 // 8: tekerleme
 s8:{build(w){base(w,31,freeCenter);w.o.P=pam(w,-2.8,0,1.2,PI);w.o.K=tos(w,2.9,.3,1.1,PI);w.o.bs=[];
   ['#ff3b4e','#2f8bff','#ffcc1a','#2fcf5a','#ff6fb5'].forEach((c,i)=>{const b=makeBalloon(c,.01);b.userData={x:[-10,-6.5,6.8,10,12.5][i],sp:.4+.1*i,ph:i*.7};w.scene.add(b);w.o.bs.push(b)})},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K;drift(w,t);
   o.bs.forEach((b,i)=>{const u=((t*b.userData.sp+b.userData.ph*.4)%3.2);b.position.set(b.userData.x+Math.sin(t+i)*.4,-3+u*5.5,-3-(i%3));b.rotation.z=Math.sin(t*1.3+i)*.08});
   const hopsAt=i=>[0,.42,.84].map(d=>cu[i]+ln[i]-1.3+d);
   const kR=raise(t,cu[1]+.05,cu[2]-.05),kL=raise(t,cu[2]+.05,cu[3]-.05);
   let hop=0;for(const i of[1,2])for(const h of hopsAt(i))hop=Math.max(hop,bounce(t,h,.4,.5));
   const f=clamp((t-cu[3])/ln[3]);let psi=PI;
   if(t>=cu[3]){psi=f<.12?PI:(f<.3?lerp(PI,PI-.8,sstep(.12,.3,f)):(f<.5?lerp(PI-.8,PI+.8,sstep(.3,.5,f)):lerp(PI+.8,PI,sstep(.5,.62,f))));hop=Math.max(hop,f>.62?Math.abs(Math.sin((f-.62)*ln[3]*3.4))*.55:0)}
   P.root.rotation.y=psi;K.root.rotation.y=psi;
   const wig=Math.sin(t*4.2)*.12;
   P.pose({t,hop,mouth:mouthAmt(t,cu,ln),armA:[ARM(kR)+wig*kR,ARM(kL)+wig*kL]});K.pose({t,hop:hop*.9,mouth:.4});
   camKeys(w,t,[{t:0,p:[0,4.2,12],l:[0,2.8,-1],f:40},{t:dur,p:[.6,4.0,11.2],l:[0,2.8,-1],f:40}]);
   const kt=pop(t,.2,.6);w.g.save();w.g.translate(w.W/2,90);w.g.scale(kt,kt);RT(w.g,'Sağ Sol Tekerlemesi',0,0,76,RAINBOW,14);w.g.restore();
   if(t>=cu[1]&&t<cu[2]){const [x,y]=tipPos(w,P,0);chip(w.g,'R',clamp(x+120,190,w.W-190),clamp(y+60,160,w.H-90),pop(t,cu[1],.4))}
   if(t>=cu[2]&&t<cu[3]){const [x,y]=tipPos(w,P,1);chip(w.g,'L',clamp(x-120,190,w.W-190),clamp(y+60,160,w.H-90),pop(t,cu[2],.4))}
   if(t>=cu[3]){const seq=f<.3?'R':(f<.5?'L':'F');chip(w.g,seq,w.W/2,w.H-70,1)}}},

 // 9: veda (on yuz, hazine acik)
 s9:{build(w){base(w,35,freeCenter);const S=w.scene;w.o.ch=chest(S,0,-5);w.o.ch.setOpen(1);w.o.P=pam(w,-2.6,1.0,1.25,.15);w.o.K=tos(w,3.0,1.2,1.15,-.45);
   w.o.stars=[0,1,2].map(i=>{const s=makeStar('#ffd23f',.8);S.add(s);return s});w.o.sp=sparkle(S,10,11);w.o.bs=[];
   ['#ff3b4e','#2f8bff','#ffcc1a','#2fcf5a','#ff6fb5'].forEach((c,i)=>{const b=makeBalloon(c,.01);b.userData={x:[-10.5,-7,7,10,12.5][i],sp:.45+.1*i,ph:i*.7};S.add(b);w.o.bs.push(b)})},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K;drift(w,t);const last=t>=cu[2];
   o.bs.forEach((b,i)=>{const u=((t*b.userData.sp+b.userData.ph*.4)%3.2);b.position.set(b.userData.x+Math.sin(t+i)*.4,-3+u*5.5,-3-(i%3));b.rotation.z=Math.sin(t*1.3+i)*.08});
   o.stars.forEach((s,i)=>{s.position.set([-1.9,0,1.9][i],[3.4,4.1,3.4][i]+.15*Math.sin(t*3+i),-4.8);s.rotation.set(0,t*1.4+i,0)});sparkAround(o.sp,t,0,2.6,-5,2.8,1);
   P.pose({t,hop:bounce(t,cu[1],.4,.45)+(last?Math.abs(Math.sin(t*5))*.15:0),mouth:mouthAmt(t,cu,ln),wave:sstep(.1,.5,t)});K.pose({t,hop:bounce(t,cu[1]+.15,.4,.5),mouth:last?.5:0,look:-.2});
   camKeys(w,t,[{t:0,p:[0,3.8,13],l:[0,2.9,0],f:38},{t:dur,p:[0,4.1,15],l:[0,3.2,0],f:38}]);
   if(last){const k=pop(t,cu[2],.5);w.g.save();w.g.translate(w.W/2,112);w.g.scale(k,k);RT(w.g,'Hoşça Kalın!',0,0,116,RAINBOW,16);w.g.restore()}}},

 // kapak: on yuz Pamuk + iki buyuk ok
 kapak:{build(w){base(w,51,freeCenter);w.o.P=pam(w,0,1.0,1.45,.0)},
  frame(w,t,dur,cu,ln){const o=w.o;o.P.pose({t:1.2,mouth:.8,wave:1,look:.1,armA:[2.2,2.2]});
   camKeys(w,0,[{t:0,p:[0,4.0,13.8],l:[0,4.7,0],f:40}]);
   RT(w.g,'Sağ mı? Sol mu?',w.W/2,92,118,RAINBOW,18);
   w.g.save();w.g.translate(175,w.H-150);RR(w.g,0,0,270,176,40,'rgba(255,255,255,.95)',CL,12);arrow2d(w.g,0,-26,44,'L',CL);T(w.g,'SOL',0,48,50,CL,'#fff',0);w.g.restore();
   w.g.save();w.g.translate(w.W-175,w.H-150);RR(w.g,0,0,270,176,40,'rgba(255,255,255,.95)',CR,12);arrow2d(w.g,0,-26,44,'R',CR);T(w.g,'SAĞ',0,48,50,CR,'#fff',0);w.g.restore()}}
};
