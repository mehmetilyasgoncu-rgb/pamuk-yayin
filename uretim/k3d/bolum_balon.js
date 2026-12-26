// 3D bolum 1: Balonlarla sayalim (1-5) + renkler
import {THREE,M,mesh,SPH,RoundedBoxGeometry,makePamuk,makeTospik,makeBalloon,makeStar,meadow,lights,T,RT,RR,RAINBOW,mouthAmt,camKeys,pop,bounce,sstep,clamp,lerp} from './motor.js';

const COL={kirmizi:'#ff3b4e',mavi:'#2f8bff',sari:'#ffcc1a',yesil:'#2fcf5a',pembe:'#ff6fb5',turuncu:'#ff8a1f'};
const AD={kirmizi:'KIRMIZI',mavi:'MAVİ',sari:'SARI',yesil:'YEŞİL',pembe:'PEMBE'};
const V3=()=>new THREE.Vector3();
function base(w,seed=1,o={}){meadow(w,{seed,...o});lights(w,{pos:[-6,13,10]});w.scene.getObjectByProperty('isDirectionalLight',true);Object.assign(w.sun.shadow.camera,{left:-17,right:17,top:15,bottom:-15});}
const scr=(w,v)=>{const p=v.clone().project(w.cam);return[(p.x*.5+.5)*w.W,(-p.y*.5+.5)*w.H]};
function bundle(w,color,n,fan=.22){const g=new THREE.Group(),bs=[];for(let k=0;k<n;k++){const b=makeBalloon(color,2.3+.35*(k%3));g.add(b);bs.push(b)}w.scene.add(g);return {g,bs,n,fan}}
function sway(B,t,times,k0=0){B.bs.forEach((b,k)=>{const s=times?pop(t,times[k]-.05,.55):1;b.visible=s>.01;b.scale.setScalar(Math.max(s,.001));b.rotation.z=(k-(B.n-1)/2)*-B.fan+Math.sin(t*1.4+k*1.3+k0)*.05})}
function pam(w,x,z=0,s=1.15,ry=.25,o={}){const P=makePamuk(o);P.root.position.set(x,0,z);P.root.scale.setScalar(s);P.root.rotation.y=ry;w.scene.add(P.root);return P}
function handPos(P){P.root.updateMatrixWorld(true);const v=V3();P.hand.getWorldPosition(v);return v}
function badge(g,x,y,r,col,txt,k=1){if(k<.02)return;g.save();g.translate(x,y);g.scale(k,k);g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=col;g.fill();g.lineWidth=12;g.strokeStyle='#fff';g.stroke();T(g,txt,0,6,r*1.35,'#fff','rgba(0,0,0,.25)',10);g.restore()}
const crate=(w,x,z=0)=>{mesh(new RoundedBoxGeometry(1.5,.9,1.3,4,.08),M('#c98f4e',.7),[x,.45,z],[1,1,1],w.scene);mesh(new RoundedBoxGeometry(1.56,.14,1.36,3,.05),M('#a87036',.7),[x,.9,z],[1,1,1],w.scene)};

function countScene(key,n,seed){return{
  build(w){base(w,seed);w.o.P=pam(w,-2.6);w.o.B=bundle(w,COL[key],n)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,times=Array.from({length:n},(_,k)=>cu[1+k]);let hop=0;for(const c of times)hop=Math.max(hop,bounce(t,c,.35,.5));
    P.pose({t,hop,mouth:mouthAmt(t,cu,ln),armA:[.45,2.05+Math.sin(t*2)*.04],look:.18*Math.sin(t*.8)});
    o.B.g.position.copy(handPos(P));sway(o.B,t,times);
    w.clouds.forEach((c,i)=>c.position.x+=.004*(i+1));
    camKeys(w,t,[{t:0,p:[0,3.0,16.5],l:[0,3.0,0],f:36},{t:dur,p:[.6,3.1,14.8],l:[0,3.1,0],f:36}]);
    const c=times.filter(x=>t>=x).length,last=times[Math.max(0,c-1)];
    if(c>0)badge(w.g,w.W-170,180,100,COL[key],String(c),pop(t,last,.4));
    const fin=cu[n+1];if(t>=fin){const k=pop(t,fin,.5);w.g.save();w.g.translate(w.W/2,w.H-58);w.g.scale(k,k);RR(w.g,0,0,760,90,45,'rgba(255,255,255,.92)',COL[key],10);
      T(w.g,`${n} ${AD[key]} BALON`,0,4,56,COL[key],'#fff',0);w.g.restore()}
    {const k=pop(t,.15,.5);w.g.save();w.g.translate(210,92);w.g.scale(k,k);T(w.g,AD[key],0,0,78,COL[key],'#fff',16);w.g.restore()}}}}

export const scenes={
 s0:{build(w){base(w,3);w.o.P=pam(w,0,0,1.35,0);w.o.bs=[];const cols=Object.values(COL);for(let i=0;i<10;i++){const b=makeBalloon(cols[i%6],.01);b.userData.sp=.55+.12*(i%4);b.userData.x=-9+i*2;b.userData.z=-4-(i%3)*3;w.scene.add(b);w.o.bs.push(b)}},
  frame(w,t,dur,cu,ln){const P=w.o.P;P.pose({t,wave:sstep(.3,.8,t),up:0,mouth:mouthAmt(t,cu,ln),look:.12*Math.sin(t),hop:bounce(t,cu[1],.4,.4)});
   w.o.bs.forEach((b,i)=>{const u=((t*b.userData.sp+i*.37)%3.2);b.position.set(b.userData.x+Math.sin(t+i)*.4,-3+u*5.5,b.userData.z);b.rotation.z=Math.sin(t*1.3+i)*.08});
   camKeys(w,t,[{t:0,p:[0,3.0,16.5],l:[0,3.4,0],f:36},{t:dur,p:[0,3.2,13.8],l:[0,3.4,0],f:36}]);
   const k=pop(t,.2,.7);w.g.save();w.g.translate(w.W/2,100);w.g.scale(k,k);RT(w.g,'Balonlarla Sayalım',0,0,108,RAINBOW,16);w.g.restore();
   if(t>cu[2])T(w.g,'1   2   3   4   5',w.W/2,w.H-70,64,'#2E9BFF','#fff',12)}},
 s1:countScene('kirmizi',1,5),s2:countScene('mavi',2,6),s3:countScene('sari',3,7),s4:countScene('yesil',4,8),s5:countScene('pembe',5,9),
 s6:{build(w){base(w,11);w.o.P=pam(w,-11.3,1,1.2,.5);w.o.Bs=[];const keys=Object.keys(COL).slice(0,5);keys.forEach((k,i)=>{const x=-6.6+i*3.9;crate(w,x);const B=bundle(w,COL[k],i+1,.2);B.g.position.set(x,.95,0);w.o.Bs.push(B)})},
  frame(w,t,dur,cu,ln){const o=w.o,keys=Object.keys(COL);let cur=-1;for(let i=0;i<5;i++)if(t>=cu[1+i])cur=i;
   o.P.pose({t,mouth:mouthAmt(t,cu,ln),hop:cur>=0?bounce(t,cu[1+cur],.35,.45):0,armA:[.4,cur>=0?1.7+Math.sin(t*6)*.08:.5],look:-.3});
   o.Bs.forEach((B,i)=>{sway(B,t,Array.from({length:B.n},()=>cu[1+i]),i);if(t>=cu[1+i]){const k=bounce(t,cu[1+i],.5,.35);B.g.scale.setScalar(1+k*.12)}});
   camKeys(w,t,[{t:0,p:[-1.5,3.8,25],l:[-1.5,3.0,0],f:34},{t:dur,p:[-1.5,4.0,22.5],l:[-1.5,3.0,0],f:34}]);
   o.Bs.forEach((B,i)=>{if(t>=cu[1+i]){const p=scr(w,new THREE.Vector3(-6.6+i*3.9,.2,1.6));badge(w.g,p[0],p[1]+52,50,COL[keys[i]],String(i+1),pop(t,cu[1+i],.4))}});
   const k=pop(t,.2,.6);w.g.save();w.g.translate(w.W/2,86);w.g.scale(k,k);RT(w.g,'Hepsini Sayalım!',0,0,84,RAINBOW,14);w.g.restore()}},
 s7:{build(w){base(w,13);w.o.P=pam(w,-4.4,0,1.15,.35);w.o.T=makeTospik();w.o.T.root.scale.setScalar(1.2);w.scene.add(w.o.T.root);w.o.B1=bundle(w,COL.sari,3);w.o.B2=bundle(w,COL.pembe,5)},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,Tp=o.T,m=mouthAmt(t,cu,ln),qa=t<cu[2],walk=t<2.2;
   const sp=sstep(0,2.2,t);Tp.root.position.set(lerp(15,4.4,sp),0,.5);Tp.root.rotation.y=lerp(-1.55,-.55,sstep(2,2.9,t));Tp.pose({t,walk:walk?1:0,mouth:0,look:.1});
   P.pose({t,mouth:m,hop:bounce(t,cu[1],.4,.5)+bounce(t,cu[3],.4,.5),armA:[.45,2.05],look:.2});
   const hp=handPos(P);o.B1.g.position.copy(hp);o.B2.g.position.copy(hp);o.B1.g.visible=qa;o.B2.g.visible=!qa;sway(o.B1,t,null);sway(o.B2,t,null,2);
   camKeys(w,t,[{t:0,p:[0,3.6,18],l:[0,3.4,0],f:36},{t:dur,p:[0,3.7,16.5],l:[0,3.4,0],f:36}]);
   const Q=qa?{o:[2,3,4],a:1,t0:cu[0]+.9,t1:cu[1]}:{o:[4,5,6],a:1,t0:cu[2]+.9,t1:cu[3]};
   const ko=pop(t,Q.t0,.5);if(ko>.02){Q.o.forEach((v,i)=>{const x=930+(i-1)*195,y=190,ok=t>=Q.t1&&i===Q.a,k=ko*(ok?1+bounce(t,Q.t1,.5,.18):1);w.g.save();w.g.translate(x,y);w.g.scale(k,k);
      RR(w.g,0,0,170,190,36,ok?'#d9ffe3':'#ffffff',ok?'#2EC27E':'#9bb7d6',ok?14:8);T(w.g,String(v),0,6,120,ok?'#1c9a5a':'#2E9BFF','#fff',0);w.g.restore()})}
   if(t<2.6)RT(w.g,'Soru Zamanı!',w.W/2,w.H-80,76,RAINBOW,14)}},
 s8:{build(w){base(w,17);w.o.Bs=[];Object.keys(COL).slice(0,5).forEach((k,i)=>{const x=-8.5+i*4.25;crate(w,x,-3.5);const B=bundle(w,COL[k],i+1,.2);B.g.position.set(x,.95,-3.5);w.o.Bs.push(B)});
   w.o.P=pam(w,0,2.5,1.3,0);w.o.T=makeTospik();w.o.T.root.scale.setScalar(1.15);w.o.T.root.position.set(5.2,0,3.2);w.o.T.root.rotation.y=-.5;w.scene.add(w.o.T.root);
   w.o.st=[];for(let i=0;i<30;i++){const s=makeStar(['#ffd23f','#ff6fb5','#2f8bff','#2fcf5a','#ff8a1f'][i%5],.28);s.userData={x:-12+Math.random()*24,z:-2+Math.random()*8,sp:1.5+Math.random()*2,ph:Math.random()*9};w.scene.add(s);w.o.st.push(s)}},
  frame(w,t,dur,cu,ln){const o=w.o;let act=-1;for(let i=0;i<cu.length;i++)if(t>=cu[i]&&t<cu[i]+ln[i]+.25)act=i;const hopAt=(t,c)=>Math.abs(Math.sin((t-c)*Math.PI/.55))*.55;
   const hp=act>=1?hopAt(t,cu[act]):0;o.P.pose({t,hop:hp,squash:act>=1?.5*(1-hp):0,mouth:mouthAmt(t,cu,ln),up:act>=1?1:0,wave:act==0?1:0,look:.2*Math.sin(t*3)});
   o.T.pose({t,hop:act>=1?hopAt(t+.25,cu[act])*.8:0,mouth:act>=1?.5:0,look:-.3});
   o.Bs.forEach((B,i)=>{sway(B,t,null,i);const on=act>=1&&(act-1===i||(act===4&&i===4)||(act===4&&i===3));B.g.position.y=.95+(on?Math.abs(Math.sin(t*6))*.4:0);B.g.scale.setScalar(1+(on?.12:0))});
   o.st.forEach(s=>{const u=s.userData,k=sstep(cu[1],cu[1]+.5,t);s.visible=k>0;s.position.set(u.x,9-((t*u.sp+u.ph)%10)*1.1,u.z);s.rotation.set(t*u.sp,t*2+u.ph,0)});
   camKeys(w,t,[{t:0,p:[0,3.8,20],l:[0,3.4,0],f:36},{t:dur,p:[0,3.6,17.5],l:[0,3.4,0],f:36}]);
   const k=pop(t,.2,.6);w.g.save();w.g.translate(w.W/2,84);w.g.scale(k,k);RT(w.g,'Balon Şarkısı',0,0,88,RAINBOW,14);w.g.restore()}},
 s9:{build(w){base(w,19);w.o.P=pam(w,-1.5,0,1.3,.1);w.o.B=bundle(w,COL.kirmizi,5);w.o.B.bs.forEach((b,i)=>b.children.forEach(c=>c.isMesh&&c.material&&0));
   const cols=['kirmizi','mavi','sari','yesil','pembe'];w.o.B.bs.forEach((b,i)=>b.traverse(c=>{if(c.isMesh&&c.userData.balloon)c.material=M(COL[cols[i]],.12,0,{clearcoat:1,clearcoatRoughness:.06,sheen:.3})}));w.o.fly=0},
  frame(w,t,dur,cu,ln){const o=w.o,P=o.P,rel=cu[1]+.2,fl=Math.max(0,t-rel);
   P.pose({t,mouth:mouthAmt(t,cu,ln),armA:[t>rel?2.4+Math.sin(t*9)*.35:.45,t>rel?.5:2.05],look:.1*Math.sin(t*1.5),hop:bounce(t,rel+.2,.4,.3)});
   const hp=handPos(P);o.B.g.position.set(hp.x+(fl>0?fl*.6:0),hp.y+fl*fl*1.1,hp.z);sway(o.B,t,null);
   w.clouds.forEach((c,i)=>c.position.x+=.004*(i+1));
   camKeys(w,t,[{t:0,p:[0,3.0,15],l:[0,3.2,0],f:36},{t:dur,p:[0,3.8,17],l:[0,3.6,0],f:36}]);
   if(t>cu[1]){const k=pop(t,cu[1],.5);w.g.save();w.g.translate(w.W/2,110);w.g.scale(k,k);RT(w.g,'Hoşça Kal!',0,0,116,RAINBOW,16);w.g.restore()}}}
,
 kapak:{build(w){base(w,23);w.o.P=pam(w,-3.6,0,1.55,.2);const B=bundle(w,COL.kirmizi,5,.26);B.bs.forEach((b,i)=>b.position.y=-1.1+ (i%2)*.3);const cols=['kirmizi','mavi','sari','yesil','pembe'];
   B.bs.forEach((b,i)=>b.traverse(c=>{if(c.isMesh&&c.userData.balloon)c.material=M(COL[cols[i]],.12,0,{clearcoat:1,clearcoatRoughness:.06})}));w.o.B=B;
   w.o.ex=[];[['mavi',5.2,.6],['sari',7.6,1.4],['pembe',3.6,2.4],['yesil',9.4,.2]].forEach(([c,x,z],i)=>{const b=makeBalloon(COL[c],.5);b.position.set(x,.8+i*.5,z-2);b.rotation.z=(i%2?-1:1)*.1;w.scene.add(b)})},
  frame(w,t,dur,cu,ln){const P=w.o.P;P.pose({t:1.2,mouth:.8,armA:[.4,2.1],look:.15,laugh:0});w.o.B.g.position.copy(handPos(P));sway(w.o.B,1.2,null);
   camKeys(w,0,[{t:0,p:[0,4.2,16.5],l:[0,4.3,0],f:38}]);
   RT(w.g,'Balonlarla Sayalım',w.W/2,82,100,RAINBOW,16);T(w.g,'1 · 2 · 3 · 4 · 5',w.W/2,172,58,'#1F5FA8','#fff',12)}}
};
