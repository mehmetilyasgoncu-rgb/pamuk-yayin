// 3D bolum: Saklambac (Pamuk + Tospik). Yer kavramlari: arkasinda, yaninda, icinde, altinda, ustunde.
// Akis: giris -> sayma 1-5 (Tospik saklanir) -> 5 tur (cali, kaya, kutu, banka, buyuk kaya) -> quiz -> tekerleme -> veda.
import {THREE,M,mesh,SPH,RoundedBoxGeometry,makePamuk,makeTospik,makeBalloon,makeTree,meadow,lights,T,RT,RR,RAINBOW,mouthAmt,camKeys,pop,bounce,sstep,clamp,lerp} from './motor.js';

const PI2=Math.PI/2;
function base(w,seed=1,o={}){meadow(w,{seed,flowers:8,...o});lights(w,{pos:[-6,13,10]});
  Object.assign(w.sun.shadow.camera,{left:-17,right:17,top:15,bottom:-15});w.sun.shadow.camera.updateProjectionMatrix();
  w.clouds.forEach(c=>c.userData.x0=c.position.x)}
const drift=(w,t)=>w.clouds.forEach((c,i)=>c.position.x=c.userData.x0+t*.12*(i+1));
function pam(w,x,z=0,s=1.15,ry=.25,o={}){const P=makePamuk(o);P.root.position.set(x,0,z);P.root.scale.setScalar(s);P.root.rotation.y=ry;w.scene.add(P.root);return P}
function tos(w,x,z=0,s=1.2,ry=-.5){const K=makeTospik();K.root.position.set(x,0,z);K.root.scale.setScalar(s);K.root.rotation.y=ry;w.scene.add(K.root);return K}
const scr=(w,v)=>{w.cam.updateMatrixWorld(true);const p=v.clone().project(w.cam);return[(p.x*.5+.5)*w.W,(-p.y*.5+.5)*w.H]};

// ---------- saklanma yerleri ----------
function bush(w,x,z=0,s=1.1){const g=new THREE.Group(),cs=['#2fa84a','#3dbb55','#27963f'];
 [[0,1.0,0,1.55,1.15,1.15,0],[-1.45,.82,.15,1.15,.92,1,1],[1.45,.82,.1,1.2,.95,1,2],[-.6,1.75,-.1,.95,.8,.85,1],[.65,1.7,0,.95,.78,.85,0],[0,.6,.9,1.3,.7,.7,2]]
  .forEach(([px,py,pz,sx,sy,sz,c])=>mesh(SPH,M(cs[c],.85),[px,py,pz],[sx,sy,sz],g));
 for(const [px,py,pz] of [[-.8,1.2,1.0],[.5,1.0,1.1],[1.5,1.2,.8],[-1.7,.9,.9],[.1,1.9,.7]])mesh(SPH,M('#ff4b5c',.4),[px,py,pz],[.15,.15,.15],g);
 g.position.set(x,0,z);g.scale.setScalar(s);w.scene.add(g);return g}
function rock(w,x,z=0,s=1,c='#9aa5b8'){const g=new THREE.Group(),m=M(c,.9),m2=M('#7e8aa0',.9);
 mesh(SPH,m,[0,.95,0],[2.3,1.45,1.9],g);mesh(SPH,m,[-1.5,.55,.5],[1.2,.8,1.0],g);mesh(SPH,m2,[1.6,.5,.3],[1.0,.7,.9],g);
 mesh(SPH,M('#6fbf5a',.9),[.3,2.15,.1],[1.1,.28,.9],g);
 g.position.set(x,0,z);g.scale.setScalar(s);w.scene.add(g);return g}
function crate(w,x,z=0,s=1){const g=new THREE.Group(),wood=M('#d99a4e',.7),dark=M('#a8672b',.8),inner=M('#8f5420',.85),RB=(a,b,c)=>new RoundedBoxGeometry(a,b,c,3,.08);
 mesh(RB(3.9,.3,3.8),dark,[0,.15,0],[1,1,1],g);
 mesh(RB(3.9,2.2,.28),wood,[0,1.1,1.76],[1,1,1],g);mesh(RB(3.9,2.2,.28),inner,[0,1.1,-1.76],[1,1,1],g);
 mesh(RB(.28,2.2,3.8),wood,[-1.8,1.1,0],[1,1,1],g);mesh(RB(.28,2.2,3.8),wood,[1.8,1.1,0],[1,1,1],g);
 for(const y of[.55,1.65])mesh(RB(4.0,.22,.14),dark,[0,y,1.9],[1,1,1],g);
 mesh(RB(.3,2.2,.14),dark,[-1.7,1.1,1.9],[1,1,1],g);mesh(RB(.3,2.2,.14),dark,[1.7,1.1,1.9],[1,1,1],g);
 g.position.set(x,0,z);g.scale.setScalar(s);w.scene.add(g);return g}
function bench(w,x,z=0,s=1){const g=new THREE.Group(),seat=M('#e0a35a',.65),leg=M('#a8672b',.75),RB=(a,b,c,r=.1)=>new RoundedBoxGeometry(a,b,c,3,r);
 mesh(RB(6.4,.4,1.9),seat,[0,2.7,0],[1,1,1],g);mesh(RB(6.4,1.3,.3),seat,[0,3.6,-.8],[1,1,1],g);
 for(const sx of[-2.8,2.8])for(const sz of[-.7,.7])mesh(RB(.4,2.5,.4,.08),leg,[sx,1.25,sz],[1,1,1],g);
 mesh(RB(.4,1.5,.4,.08),leg,[-2.8,3.4,-.8],[1,1,1],g);mesh(RB(.4,1.5,.4,.08),leg,[2.8,3.4,-.8],[1,1,1],g);
 g.position.set(x,0,z);g.scale.setScalar(s);w.scene.add(g);return g}

// ---------- 2D bindirme ----------
const WORDS={arka:['ARKASINDA','#7A55C8'],yan:['YANINDA','#e6683c'],ic:['İÇİNDE','#1c9a5a'],alt:['ALTINDA','#2f7fd6'],ust:['ÜSTÜNDE','#d98300']};
function ball(g,x,y,r){g.beginPath();g.arc(x,y,r,0,7);g.fillStyle='#3FAE8C';g.fill();g.lineWidth=r*.18;g.strokeStyle='#1f6e57';g.stroke();g.fillStyle='#16161f';g.beginPath();g.arc(x-r*.3,y-r*.1,r*.1,0,7);g.arc(x+r*.3,y-r*.1,r*.1,0,7);g.fill()}
function sq(g,x,y,s,col='#d99a4e'){g.beginPath();g.roundRect(x-s/2,y-s/2,s,s,s*.18);g.fillStyle=col;g.fill();g.lineWidth=s*.08;g.strokeStyle='#8a5320';g.stroke()}
function icon(g,key,x,y,r){g.save();g.translate(x,y);
 if(key==='arka'){ball(g,r*.45,-r*.1,r*.42);sq(g,-r*.1,r*.1,r*1.0)}
 else if(key==='yan'){sq(g,-r*.55,r*.1,r*.95);ball(g,r*.7,r*.12,r*.42)}
 else if(key==='ic'){ball(g,0,-r*.12,r*.4);g.beginPath();g.roundRect(-r*.55,-r*.2,r*1.1,r*.85,r*.12);g.fillStyle='#d99a4e';g.fill();g.lineWidth=r*.08;g.strokeStyle='#8a5320';g.stroke()}
 else if(key==='alt'){ball(g,0,r*.22,r*.36);for(const sx of[-.65,.65]){g.fillStyle='#b9772f';g.fillRect(sx*r-r*.07,-r*.26,r*.14,r*.85)}g.fillStyle='#d99a4e';g.beginPath();g.roundRect(-r*.8,-r*.5,r*1.6,r*.24,r*.08);g.fill();g.lineWidth=r*.06;g.strokeStyle='#8a5320';g.stroke()}
 else{sq(g,0,r*.22,r*.9);ball(g,0,-r*.5,r*.38)}
 g.restore()}
function banner(g,w,key,k){if(k<.02)return;const [txt,col]=WORDS[key];g.save();g.translate(w.W/2,w.H-60);g.scale(k,k);RR(g,0,0,620,104,52,'rgba(255,255,255,.95)',col,10);icon(g,key,-218,2,42);T(g,txt,60,5,62,col,'#fff',0);g.restore()}
function star2(g,x,y,r,col='#ffd23f',st='#fff'){g.save();g.translate(x,y);g.beginPath();for(let i=0;i<10;i++){const rr=i%2?r*.45:r,a=i/10*Math.PI*2-Math.PI/2;i?g.lineTo(Math.cos(a)*rr,Math.sin(a)*rr):g.moveTo(Math.cos(a)*rr,Math.sin(a)*rr)}g.closePath();g.fillStyle=col;g.fill();g.lineWidth=r*.14;g.strokeStyle=st;g.lineJoin='round';g.stroke();g.restore()}
function dots(g,w,n,tNew){RR(g,w.W-176,56,310,74,37,'rgba(255,255,255,.88)','#7A55C8',6);
 for(let i=0;i<5;i++){const x=w.W-286+i*58,on=i<n,k=on&&i===n-1&&tNew!=null?.8+.4*pop(tNew,0,.5):1;if(on)star2(g,x,56,26*k);else star2(g,x,56,24,'#e6eaf2','#c9d0de')}}
function badge(g,x,y,r,col,txt,k=1){if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=col;g.fill();g.lineWidth=12;g.strokeStyle='#fff';g.stroke();T(g,txt,0,6,r*1.35,'#fff','rgba(0,0,0,.25)',10);g.restore()}
function plate(g,w,txt,k,col='#7A55C8',y=94,size=62){if(k<.02)return;g.save();g.translate(w.W/2,y);g.scale(k,k);g.font='bold '+size+'px "DejaVu Sans",Arial,sans-serif';const tw=g.measureText(txt).width+90;RR(g,0,0,tw,size+36,(size+36)/2,'rgba(255,255,255,.93)',col,9);T(g,txt,0,4,size,col,'#fff',0);g.restore()}

// ---------- hareket yardimcilari ----------
function stroll(P,t,t0,t1,a,b,o={}){const k=sstep(t0,t1,t);P.root.position.x=lerp(a[0],b[0],k);P.root.position.z=lerp(a[1],b[1],k);
 const mv=t>t0&&t<t1;P.root.rotation.y=mv?Math.sign(b[0]-a[0])*.5:(o.ry!=null?o.ry:.15);return mv?Math.abs(Math.sin((t-t0)*6.5))*(o.h||.5):0}
const spk=(t,cu,ln)=>mouthAmt(t,cu,ln);
const ckd=(w,t,dy,keys)=>camKeys(w,t,keys.map(k=>({...k,l:[k.l[0],k.l[1]+dy,k.l[2]]})));

// ---------- sahneler ----------
export const scenes={
 // 0: giris
 s0:{build(w){base(w,3);bush(w,-9.4,-5.5,1.0);rock(w,-3.4,-7,1.0);crate(w,3.4,-6.2,1.0);bench(w,10.2,-6.5,.9);
   w.o.P=pam(w,-2.8,.8,1.3,.15);w.o.K=tos(w,16,.8,1.25,-1.55);w.o.bs=[];
   [['#ff3b4e',-11.5],['#2f8bff',12],['#ffcc1a',-7]].forEach(([c,x],i)=>{const b=makeBalloon(c,.01);b.userData={x,sp:.5+.12*i};w.scene.add(b);w.o.bs.push(b)})},
  frame(w,t,dur,cu,ln){const o=w.o;drift(w,t);
   o.P.pose({t,wave:sstep(.3,.8,t),mouth:spk(t,cu,ln),look:.12*Math.sin(t),hop:bounce(t,cu[1],.4,.4)});
   o.K.root.position.x=lerp(15,4.6,sstep(0,2.9,t));o.K.root.rotation.y=lerp(-1.55,-.55,sstep(2.6,3.4,t));o.K.pose({t,walk:t<3.1?1:0,look:.1});
   o.bs.forEach((b,i)=>{const u=((t*b.userData.sp+i*.37)%3.2);b.position.set(b.userData.x+Math.sin(t+i)*.4,-3+u*5.5,-3-i);b.rotation.z=Math.sin(t*1.3+i)*.08});
   camKeys(w,t,[{t:0,p:[0,3.4,17.5],l:[0,3.2,0],f:36},{t:dur,p:[0,3.5,14.8],l:[0,3.2,0],f:36}]);
   const k=pop(t,.2,.7);w.g.save();w.g.translate(w.W/2,100);w.g.scale(k,k);RT(w.g,'Saklambaç',0,0,118,RAINBOW,18);w.g.restore();
   plate(w.g,w,'Haydi saklambaç oynayalım!',pop(t,cu[2]-.2,.5),'#2f9a7d',w.H-44,46)}},

 // 1: sayma (gozler kapali), Tospik calinin arkasina gider
 s1:{build(w){base(w,29);const tr=makeTree(2.2);tr.position.set(-9.4,0,-1.6);w.scene.add(tr);bush(w,7.0,0,1.1);
   w.o.P=pam(w,-4.4,1.2,1.2,.3);w.o.K=tos(w,.8,1.3,1.1,PI2)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K;drift(w,t);
   const times=[2,3,4,5,6].map(i=>cu[i]);let hop=0;for(const c of times)hop=Math.max(hop,bounce(t,c,.35,.4));
   const eyes=t>cu[1]+.6&&t<cu[7]+.1;
   P.pose({t,hop:hop+bounce(t,cu[7]+.1,.4,.5),mouth:spk(t,cu,ln),laugh:eyes?1:0,look:eyes?-.35:.1,up:t>cu[7]+.1?1:0,armA:t<=cu[7]+.1?[.45,.55]:null,idle:eyes?.5:1});
   const ta=cu[1]+.3,tb=cu[4]+.2,tc=cu[6]+1.0;
   const u1=sstep(ta,tb,t),u2=sstep(tb,tc,t);
   K.root.position.x=lerp(lerp(.8,4.8,u1),7.0,u2);K.root.position.z=lerp(lerp(1.3,1.7,u1),-2.7,u2);
   K.root.rotation.y=lerp(PI2,2.65,sstep(tb-.3,tb+.5,t))+(t>tc?lerp(0,-2.65,sstep(tc,tc+.5,t)):0);
   K.pose({t,walk:(t>ta&&t<tc)?1:0,look:.0});
   camKeys(w,t,[{t:0,p:[-.5,3.8,19],l:[-.3,2.9,0],f:36},{t:dur,p:[1.6,3.5,16.2],l:[1.2,2.8,0],f:36}]);
   const c=times.filter(x=>t>=x).length;if(c>0)badge(w.g,w.W-170,180,92,'#FFB300',String(c),pop(t,times[c-1],.4));
   plate(w.g,w,eyes?'Gözler kapalı!':'Saklambaç',pop(t,.2,.6),eyes?'#2E9BFF':'#7A55C8',90,60)}},

 // 2: arkasinda (cali)
 s2:{build(w){base(w,31);bush(w,4.2,0,1.15);w.o.P=pam(w,-6.2,1.8,1.12,.4);w.o.K=tos(w,4.2,-2.5,.85,0)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K,f=cu[2],fd=t>=f;drift(w,t);
   const hop=stroll(P,t,cu[1]+.1,cu[1]+1.9,[-6.2,1.8],[-.6,2.6]);
   P.pose({t,hop:hop+bounce(t,f,.45,.7),mouth:spk(t,cu,ln),look:fd?.4:.5,up:fd?sstep(f,f+.3,t):0,armA:fd?null:[.45,.6]});
   const fk=sstep(f+.1,f+1.1,t);K.root.position.set(lerp(4.2,8.2,fk),0,lerp(-2.5,.5,fk));
   K.root.rotation.y=lerp(lerp(0,PI2,sstep(f,f+.3,t)),-.35,sstep(f+.95,f+1.4,t));
   K.pose({t,walk:(fk>0&&fk<1)?1:0,hop:bounce(t,f+1.2,.4,.55),mouth:t>f+1.3?.5:0});
   ckd(w,t,-.32,[{t:0,p:[.5,3.8,18],l:[.5,2.8,0],f:36},{t:cu[1],p:[.5,3.8,18],l:[.5,2.8,0],f:36},{t:cu[1]+1.6,p:[2.0,3.6,14.8],l:[2.4,2.7,0],f:36},{t:dur,p:[2.4,3.6,14.4],l:[2.4,2.7,0],f:36}]);
   dots(w.g,w,fd?1:0,fd?t-f:null);if(!fd)plate(w.g,w,'Tospik nerede?',pop(t,cu[0]+.1,.5),'#2f9a7d',92,56);
   banner(w.g,w,'arka',pop(t,cu[3],.45))}},

 // 3: yaninda (kucuk kaya)
 s3:{build(w){base(w,33);rock(w,-3.8,0,1.0);w.o.P=pam(w,6.6,2.0,1.12,-.4);w.o.K=tos(w,-7.8,.5,1.0,.2)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K,f=cu[2],fd=t>=f;drift(w,t);
   const hop=stroll(P,t,cu[1]+.1,cu[1]+1.9,[6.6,2.0],[1.2,2.7]);
   P.pose({t,hop:hop+bounce(t,f,.45,.7),mouth:spk(t,cu,ln),look:fd?-.5:-.4,up:fd?sstep(f,f+.3,t):0,armA:fd?null:[.45,.6]});
   K.root.rotation.y=lerp(.2,.7,sstep(f,f+.4,t));K.root.position.set(-7.8,0,.5);
   K.pose({t,look:fd?.0:.2,hop:bounce(t,f+.1,.4,.6)+bounce(t,f+.7,.4,.4),mouth:fd?.5:0});
   ckd(w,t,-.32,[{t:0,p:[3.5,3.8,18],l:[1.5,2.8,0],f:36},{t:cu[1],p:[3.5,3.8,18],l:[1.5,2.8,0],f:36},{t:cu[1]+1.8,p:[-1.6,3.6,15],l:[-2.2,2.6,0],f:36},{t:dur,p:[-2.0,3.6,14.6],l:[-2.4,2.6,0],f:36}]);
   dots(w.g,w,fd?2:1,fd?t-f:null);if(!fd)plate(w.g,w,'Tospik nerede?',pop(t,cu[0]+.1,.5),'#2f9a7d',92,56);
   banner(w.g,w,'yan',pop(t,cu[3],.45))}},

 // 4: icinde (kutu)
 s4:{build(w){base(w,35);crate(w,1.2,0,1.0);w.o.P=pam(w,-6.2,1.8,1.12,.4);w.o.K=tos(w,1.2,.05,.62,0)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K,f=cu[2],fd=t>=f;drift(w,t);
   const hop=stroll(P,t,cu[1]+.1,cu[1]+1.9,[-6.2,1.8],[-3.4,2.5]);
   P.pose({t,hop:hop+bounce(t,f+.9,.45,.7),mouth:spk(t,cu,ln),look:.45,up:t>f+.9?sstep(f+.9,f+1.2,t):0,armA:t>f+.9?null:[.45,.6]});
   const fk=clamp((t-f)/1.1);K.root.position.set(lerp(1.2,6.4,sstep(0,1,fk)),0,lerp(.05,1.7,sstep(0,1,fk)));
   K.root.rotation.y=lerp(0,-.35,sstep(.5,1,fk));K.root.scale.setScalar(lerp(.62,.95,sstep(0,1,fk)));
   K.pose({t,hop:t<f?.25:(fk<1?4*fk*(1-fk)*3.4+lerp(.25,0,fk):bounce(t,f+1.15,.4,.5)),mouth:t>f+1.2?.5:0});
   ckd(w,t,-.32,[{t:0,p:[-2.5,4.0,17.5],l:[1.2,2.6,0],f:36},{t:cu[1],p:[-2.5,4.0,17.5],l:[1.2,2.6,0],f:36},{t:cu[1]+1.8,p:[.2,4.0,14.8],l:[1.4,2.6,0],f:36},{t:dur,p:[.6,4.0,15.6],l:[2.0,2.6,0],f:36}]);
   dots(w.g,w,fd?3:2,fd?t-f:null);if(!fd)plate(w.g,w,'Tospik nerede?',pop(t,cu[0]+.1,.5),'#2f9a7d',92,56);
   banner(w.g,w,'ic',pop(t,cu[3],.45))}},

 // 5: altinda (banka)
 s5:{build(w){base(w,37);bench(w,0,0,1.0);w.o.P=pam(w,-8.2,2.0,1.12,.4);w.o.K=tos(w,0,.1,.8,Math.PI)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K,f=cu[2],fd=t>=f;drift(w,t);
   const hop=stroll(P,t,cu[1]+.1,cu[1]+1.9,[-8.2,2.0],[-4.8,2.6]);const bend=sstep(cu[1]+1.9,cu[1]+2.5,t)*(1-sstep(f,f+.3,t));
   P.pose({t,hop:hop+bounce(t,f,.45,.7),mouth:spk(t,cu,ln),look:.5,tilt:bend*.25,up:fd?sstep(f,f+.3,t):0,armA:fd?null:[.45,.6]});P.root.rotation.x=bend*.28;
   const fk=sstep(f+.1,f+1.2,t);K.root.position.set(lerp(0,4.9,fk),0,lerp(.1,1.5,fk));
   K.root.rotation.y=lerp(Math.PI,lerp(PI2,-.3,sstep(f+.9,f+1.4,t)),sstep(f,f+.5,t));K.root.scale.setScalar(lerp(.8,.95,fk));
   K.pose({t,walk:(fk>0&&fk<1)?1:0,hop:bounce(t,f+1.3,.4,.55),mouth:t>f+1.4?.5:0});
   ckd(w,t,-.32,[{t:0,p:[4.0,2.2,16],l:[0,2.4,0],f:36},{t:cu[1],p:[4.0,2.2,16],l:[0,2.4,0],f:36},{t:cu[1]+2,p:[-1.0,2.6,14.4],l:[-.4,2.4,0],f:36},{t:dur,p:[.4,3.4,15.4],l:[0,2.5,0],f:36}]);
   dots(w.g,w,fd?4:3,fd?t-f:null);if(!fd)plate(w.g,w,'Tospik nerede?',pop(t,cu[0]+.1,.5),'#2f9a7d',92,56);
   banner(w.g,w,'alt',pop(t,cu[3],.45))}},

 // 6: ustunde (buyuk kaya)
 s6:{build(w){base(w,39);rock(w,-2.0,0,1.25);w.o.P=pam(w,7.0,2.0,1.12,-.4);w.o.K=tos(w,-1.7,.2,1.0,0)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K,f=cu[2],fd=t>=f;drift(w,t);
   const hop=stroll(P,t,cu[1]+.1,cu[1]+1.9,[7.0,2.0],[2.8,2.6]);
   P.pose({t,hop:hop+bounce(t,f,.45,.8),mouth:spk(t,cu,ln),look:fd?-.5:-.2+Math.min(.5,Math.max(0,(t-cu[1]-1.9)*.5))*0,up:fd?sstep(f,f+.3,t):0,armA:fd?null:[.45,t>cu[1]+1.9?1.1:.6]});
   K.root.position.set(-1.7,3.0,.2);K.root.rotation.y=fd?lerp(0,.5,sstep(f,f+.5,t)):0;
   K.pose({t,hop:3.0+bounce(t,f+.05,.4,.7)+bounce(t,f+.7,.4,.45),mouth:t>f+.2?.5:0,look:fd?.3:0});
   ckd(w,t,-.32,[{t:0,p:[3.0,4.4,19.5],l:[0,3.2,0],f:36},{t:cu[1],p:[3.0,4.4,19.5],l:[0,3.2,0],f:36},{t:cu[1]+1.8,p:[1.6,4.6,16.6],l:[-.4,3.4,0],f:36},{t:dur,p:[1.2,4.6,16.2],l:[-.6,3.5,0],f:36}]);
   dots(w.g,w,fd?5:4,fd?t-f:null);if(!fd)plate(w.g,w,'Tospik nerede?',pop(t,cu[0]+.1,.5),'#2f9a7d',92,56);
   banner(w.g,w,'ust',pop(t,cu[3],.45))}},

 // 7: quiz
 s7:{build(w){base(w,41);crate(w,3.6,0,1.0);w.o.P=pam(w,-4.6,1.6,1.15,.3);w.o.K=tos(w,3.6,.05,.72,0)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K,f=cu[2],fd=t>=f;drift(w,t);
   P.pose({t,hop:bounce(t,cu[0],.4,.35)+bounce(t,f,.45,.6),mouth:spk(t,cu,ln),look:.35,up:fd?1:0,armA:fd?null:[.45,t>cu[1]+.6?1.0:.5]});
   K.root.position.set(3.6,0,.05);K.root.rotation.y=-.1;
   K.pose({t,hop:2.4+Math.sin(t*2.2)*.05+bounce(t,f,.5,.5),mouth:fd?.6:0,look:Math.sin(t*1.3)*.25});
   camKeys(w,t,[{t:0,p:[0,4.4,18],l:[0,4.15,0],f:36},{t:dur,p:[.3,4.4,16.8],l:[.2,4.15,0],f:36}]);
   const keys=['arka','ic','ust'],k0=pop(t,cu[1]+.9,.55);
   if(k0>.02)keys.forEach((key,i)=>{const ok=fd&&key==='ic',dim=fd&&!ok,kk=k0*(ok?1+bounce(t,f,.5,.12):1)*(dim?1-.25*sstep(f,f+.4,t):1),[txt,col]=WORDS[key];
     w.g.save();w.g.translate(w.W/2+(i-1)*352,128);w.g.scale(kk,kk);w.g.globalAlpha=dim?1-.45*sstep(f,f+.4,t):1;
     RR(w.g,0,0,330,214,40,ok?'#d9ffe3':'#ffffff',ok?'#2EC27E':col,ok?14:8);icon(w.g,key,0,-28,60);T(w.g,txt,0,70,40,ok?'#1c9a5a':col,'#fff',0);w.g.restore()});
   if(t<cu[1])plate(w.g,w,'Soru Zamanı!',pop(t,.2,.6),'#d98300',w.H-60,62)}},

 // 8: tekerleme
 s8:{build(w){base(w,43);bush(w,-7.2,-3.2,1.1);crate(w,-.6,-3.0,1.0);rock(w,7.4,-3.0,.95);rock(w,-3.6,2.2,.9);bench(w,4.4,2.0,.85);
   w.o.P=pam(w,-7.2,5,.85,.35);w.o.K=tos(w,0,0,.85,0);
   const st=(key,x,y,z,s,ry,t0)=>({key,x,y,z,s,ry,t0});w.o.stops=null},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,K=o.K;drift(w,t);
   const stops=[
    {key:'arka',x:-7.2,y:1.7,z:-4.9,s:.95,ry:0,t0:cu[2]+.15},
    {key:'yan',x:-.1,y:0,z:2.6,s:.9,ry:.35,t0:cu[2]+.5*ln[2]},
    {key:'ic',x:-.6,y:2.0,z:-3.0,s:.7,ry:0,t0:cu[3]+.15},
    {key:'alt',x:4.4,y:0,z:2.1,s:.72,ry:0,t0:cu[3]+.5*ln[3]},
    {key:'ust',x:7.7,y:2.4,z:-2.8,s:1.0,ry:-.1,t0:cu[4]+.1}];
   let cur=-1;stops.forEach((s,i)=>{if(t>=s.t0)cur=i});
   const bt=cu[4]+.62*ln[4];
   if(cur<0){K.root.visible=false}else{const s=stops[cur],k=pop(t,s.t0,.4);K.root.visible=k>.02;K.root.scale.setScalar(Math.max(.001,s.s*k));K.root.position.set(s.x,0,s.z);K.root.rotation.y=s.ry;
    K.pose({t,hop:s.y+bounce(t,s.t0+.1,.4,.5)+(cur===4?bounce(t,bt,.45,.9):0),mouth:(t>bt)?.7:.2,look:Math.sin(t*3)*.2})}
   const beat=Math.abs(Math.sin(t*4.2))*.35;
   P.pose({t,hop:beat,mouth:spk(t,cu,ln),wave:t>bt?1:0,look:.3+Math.sin(t*2)*.2,armA:t>bt?null:[.5+Math.sin(t*4.2)*.25,.5-Math.sin(t*4.2)*.25]});
   camKeys(w,t,[{t:0,p:[-.8,5.0,21.5],l:[-.8,2.5,0],f:36},{t:dur,p:[-.4,4.6,20],l:[-.6,2.5,0],f:36}]);
   const kt=pop(t,.2,.6);w.g.save();w.g.translate(w.W/2,86);w.g.scale(kt,kt);RT(w.g,'Saklambaç Tekerlemesi',0,0,70,RAINBOW,14);w.g.restore();
   if(cur>=0&&t<cu[4]+ln[4]+.6)banner(w.g,w,stops[cur].key,pop(t,stops[cur].t0,.4))}},

 // 9: veda
 s9:{build(w){base(w,47);bush(w,-10.5,-5.5,1.0);rock(w,-5.5,-7,1.0);crate(w,6.2,-6.5,.95);bench(w,12.5,-7,.9);rock(w,0,-9.5,1.4);
   w.o.P=pam(w,-2.6,.8,1.3,.1);w.o.K=tos(w,4.2,.9,1.25,-.55);w.o.bs=[];
   ['#ff3b4e','#2f8bff','#ffcc1a','#2fcf5a','#ff6fb5'].forEach((c,i)=>{const b=makeBalloon(c,.01);b.userData={x:[-9.5,-6,6.5,9.8,12][i],sp:.45+.1*i,ph:i*.7};w.scene.add(b);w.o.bs.push(b)})},
  frame(w,t,dur,cu,ln){const o=w.o;drift(w,t);const last=t>cu[3];
   o.P.pose({t,wave:sstep(.2,.7,t)*(last?1:.5)+0,mouth:spk(t,cu,ln),look:.12*Math.sin(t),hop:bounce(t,cu[2],.4,.45)+(last?Math.abs(Math.sin(t*5))*.15:0)});
   o.K.pose({t,hop:bounce(t,cu[2]+.2,.4,.5),mouth:last?.5:0,look:-.2});
   o.bs.forEach((b,i)=>{const u=((t*b.userData.sp+b.userData.ph*.4)%3.2);b.position.set(b.userData.x+Math.sin(t+i)*.4,-3+u*5.5,-3-(i%3));b.rotation.z=Math.sin(t*1.3+i)*.08});
   camKeys(w,t,[{t:0,p:[0,3.6,15],l:[0,3.2,0],f:36},{t:dur,p:[0,3.9,18],l:[0,3.6,0],f:36}]);
   if(t>=cu[1]&&t<cu[2]){const keys=['arka','yan','ic','alt','ust'],i=Math.min(4,Math.floor((t-cu[1])/(ln[1]/5.2)));banner(w.g,w,keys[i],pop(t,cu[1]+i*ln[1]/5.2,.3))}
   if(last){const k=pop(t,cu[3],.5);w.g.save();w.g.translate(w.W/2,112);w.g.scale(k,k);RT(w.g,'Hoşça Kalın!',0,0,116,RAINBOW,16);w.g.restore()}}},

 // kapak
 kapak:{build(w){base(w,51);bush(w,4.6,0,1.3);w.o.P=pam(w,-4.2,1.4,1.42,.2);w.o.K=tos(w,8.9,-.4,1.15,-.5)},
  frame(w,t,dur,cu,ln){const o=w.o;o.P.pose({t:1.2,mouth:.8,wave:1,look:.15});o.K.pose({t:1.2,mouth:.5,look:-.2});
   camKeys(w,0,[{t:0,p:[1.0,4.2,17.5],l:[1.0,4.1,0],f:38}]);
   RT(w.g,'Saklambaç',w.W/2,92,128,RAINBOW,18);T(w.g,'Tospik Nerede?',w.W/2,196,66,'#ffffff','#2b2f8a',13)}}
};
