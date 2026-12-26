// Pamuk ve Mavis 3D motoru: three.js + 2D bindirme (yazi) -> tek JPEG kare.
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
export {THREE, RoundedBoxGeometry};

export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,k)=>a+(b-a)*k;
export const sstep=(a,b,x)=>{const k=clamp((x-a)/(b-a));return k*k*(3-2*k)};
export const outBack=(k)=>{k=clamp(k);const c1=1.9,c3=c1+1;return 1+c3*Math.pow(k-1,3)+c1*Math.pow(k-1,2)};
export const pop=(t,t0,d=.45)=>t<t0?0:outBack((t-t0)/d);        // 0 -> 1 (hafif tasarak)
export const bounce=(t,t0,d=.5,h=1)=>{const k=(t-t0)/d;return k<0||k>1?0:Math.sin(k*Math.PI)*h*(1-k*.5)};
export const SPH=new THREE.SphereGeometry(1,40,28);
export const mat=(c,r=.55,m=0,x={})=>x.clearcoat>.5?new THREE.MeshPhysicalMaterial({color:c,roughness:r,metalness:m,...x}):new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...Object.fromEntries(Object.entries(x).filter(([k])=>!/clearcoat|sheen/.test(k)))});
export function mesh(g,m,p=[0,0,0],s=[1,1,1],par=null){const o=new THREE.Mesh(g,m);o.position.set(...p);o.scale.set(...s);o.castShadow=true;o.receiveShadow=true;if(par)par.add(o);return o}
const _mc={};export const M=(c,r,m,x)=>{const k=c+'|'+r+'|'+m+'|'+JSON.stringify(x||{});return _mc[k]||(_mc[k]=mat(c,r,m,x))};

// ---------------- Pamuk ----------------
export function makePamuk({body='#FFFDF8',shirt=null,hat=null}={}){
  const root=new THREE.Group(), W=M(body,.5,0,{emissive:'#ffeef3',emissiveIntensity:.12}), PK=M('#ffb3c7',.5), BK=M('#16161f',.12,0,{clearcoat:1});
  const bodyG=new THREE.Group();bodyG.position.y=1.0;root.add(bodyG);
  mesh(SPH,shirt?M(shirt,.6):W,[0,0,0],[.95,1.05,.85],bodyG);
  if(!shirt){const bp=mesh(SPH,M('#fff0f4',.55),[0,-.05,.6],[.6,.7,.36],bodyG);bp.receiveShadow=false;bp.castShadow=false}
  const head=new THREE.Group();head.position.y=2.35;root.add(head);
  mesh(SPH,W,[0,0,0],[1.0,.9,.92],head);
  const ears=[],eyes=[];
  for(const s of [-1,1]){
    const piv=new THREE.Group();piv.position.set(s*.42,.62,0);head.add(piv);
    mesh(SPH,W,[0,.9,0],[.26,.95,.2],piv);mesh(SPH,PK,[0,.9,.07],[.15,.78,.1],piv);ears.push(piv);
    const eg=new THREE.Group();eg.position.set(s*.36,.1,.82);head.add(eg);eyes.push(eg);
    mesh(SPH,BK,[0,0,0],[.13,.17,.08],eg);mesh(SPH,M('#fff'),[-.04*s,.07,.06],[.05,.05,.03],eg);
    {const ch=mesh(SPH,M('#ff9db8',.7),[s*.62,-.15,.7],[.2,.12,.07],head);ch.receiveShadow=false;ch.castShadow=false}
  }
  mesh(SPH,PK,[0,-.07,.9],[.1,.075,.06],head);
  const smile=mesh(new THREE.TorusGeometry(.12,.025,8,24,Math.PI),BK,[0,-.17,.9],[1,1,1],head);smile.rotation.z=Math.PI;
  const mo=mesh(SPH,M('#5a1020',.4),[0,-.24,.9],[.13,.02,.05],head);const tg=mesh(SPH,M('#ff6f8e',.5),[0,-.29,.91],[.07,.02,.03],head);
  const arms=[];
  for(const s of [-1,1]){
    const a=new THREE.Group();a.position.set(s*.9,1.55,.1);root.add(a);mesh(SPH,W,[0,-.45,0],[.26,.5,.26],a);arms.push(a);
    mesh(SPH,W,[s*.45,.18,.35],[.4,.22,.55],root);mesh(SPH,PK,[s*.45,.2,.55],[.22,.1,.3],root);
  }
  const hand=new THREE.Object3D();hand.position.set(0,-.95,0);arms[1].add(hand);
  mesh(SPH,W,[0,.9,-.8],[.3,.3,.3],root);
  const blob=mesh(new THREE.CircleGeometry(1,32),new THREE.MeshBasicMaterial({color:'#000',transparent:true,opacity:.18,depthWrite:false}),[0,.02,0],[1.3,1,1],root);blob.rotation.x=-Math.PI/2;blob.castShadow=false;blob.receiveShadow=false;
  if(hat){const h=hat(root,head);}
  const o={root,head,bodyG,arms,hand,
    pose({t=0,hop=0,squash=0,wave=0,up=0,mouth=0,look=0,tilt=0,idle=1,armA=null,laugh=0}={}){
      root.position.y=hop;blob.position.y=-hop+.02;blob.scale.set(1.3*(1-hop*.08),1-hop*.08,1);
      const br=Math.sin(t*2.2)*.012*idle;bodyG.scale.set(1+squash*.1-br,1-squash*.15+br*1.5,1+squash*.1);
      head.position.y=2.35-squash*.15;head.rotation.y=look;head.rotation.z=tilt+Math.sin(t*1.3)*.025*idle;
      ears.forEach((e,i)=>{const s=i?1:-1;e.rotation.z=-s*(.12+Math.sin(t*2.1+i)*.05*idle)+Math.sin(t*7)*.0;});
      const ph=(t*.9)%3.4;const bl=ph>3.2?1-Math.sin((ph-3.2)/.2*Math.PI)*.9:1;eyes.forEach(e=>e.scale.y=laugh?.15:bl);
      const op=mouth>.08;smile.visible=!op;mo.visible=op;tg.visible=op;mo.scale.set(.13,.02+.15*mouth,.05);mo.position.y=-.2-.04*mouth;tg.position.y=-.27-.05*mouth;tg.scale.set(.07,.02+.03*mouth,.03);
      arms.forEach((a,i)=>{const s=i?1:-1;let ang=.35+Math.sin(t*2.2)*.03*idle;
        if(armA&&armA[i]!=null)ang=armA[i];else if(up)ang=lerp(ang,2.5,up);
        if(wave&&i===1)ang=lerp(ang,2.35+Math.sin(t*10)*.35,wave);
        a.rotation.z=s*ang;});
    }};
  return o;
}
// ---------------- Tospik (kaplumbaga) ----------------
export function makeTospik({shell='#3FAE8C'}={}){
  const root=new THREE.Group(),SK=M('#a8dd7a',.55),SH=M(shell,.35),DK=M('#2c8a6c',.4),BK=M('#16161f',.12,0,{clearcoat:1});
  const bodyG=new THREE.Group();bodyG.position.y=.9;root.add(bodyG);
  mesh(SPH,SH,[0,.25,0],[1.35,.95,1.2],bodyG);mesh(SPH,M('#f3e2a0',.6),[0,-.2,0],[1.25,.4,1.1],bodyG);
  for(const [x,z] of [[0,0],[.6,.45],[-.6,.45],[.65,-.4],[-.65,-.4],[0,.8],[0,-.8]]){const sy=.25+.95*Math.sqrt(Math.max(.01,1-(x/1.35)**2-(z/1.2)**2));const sp=mesh(SPH,DK,[x,sy-.04,z],[.3,.1,.3],bodyG);sp.receiveShadow=false;sp.castShadow=false;sp.rotation.x=z*.5;sp.rotation.z=-x*.5}
  const head=new THREE.Group();head.position.set(0,.5,1.35);root.add(head);
  mesh(SPH,SK,[0,.1,0],[.62,.55,.6],head);
  for(const s of[-1,1]){mesh(SPH,BK,[s*.25,.3,.5],[.09,.12,.06],head);mesh(SPH,M('#fff'),[s*.23,.34,.55],[.035,.035,.03],head);mesh(SPH,M('#ff9db8',.7),[s*.42,.0,.45],[.14,.09,.06],head)}
  const smile=mesh(new THREE.TorusGeometry(.1,.022,8,20,Math.PI),BK,[0,.03,.57],[1,1,1],head);smile.rotation.z=Math.PI;
  const mo=mesh(SPH,M('#5a1020',.4),[0,0,.57],[.1,.02,.04],head);
  const legs=[];for(const [x,z] of [[-.8,.7],[.8,.7],[-.8,-.7],[.8,-.7]]){const l=mesh(SPH,SK,[x,.28,z],[.34,.3,.38],root);legs.push(l)}
  mesh(new THREE.ConeGeometry(.2,.5,12),SK,[0,.35,-1.5],[1,1,1],root).rotation.x=-Math.PI/2.4;
  const blob=mesh(new THREE.CircleGeometry(1,32),new THREE.MeshBasicMaterial({color:'#000',transparent:true,opacity:.18,depthWrite:false}),[0,.02,0],[1.9,1.5,1],root);blob.rotation.x=-Math.PI/2;blob.castShadow=false;blob.receiveShadow=false;
  return {root,head,pose({t=0,walk=0,mouth=0,hop=0,look=0}={}){
    root.position.y=hop+Math.abs(Math.sin(t*6))*.07*walk;root.rotation.z=Math.sin(t*6)*.04*walk;head.rotation.y=look;head.position.y=.5+Math.sin(t*1.8)*.03;
    legs.forEach((l,i)=>{l.position.y=.28+(Math.sin(t*6+i*Math.PI/2*(i%2?1:-1))*.09)*walk});
    const op=mouth>.08;smile.visible=!op;mo.visible=op;mo.scale.set(.1,.02+.1*mouth,.04);}};
}
// ---------------- nesneler ----------------
export function makeBalloon(color,len=2.6){
  const g=new THREE.Group(),m=M(color,.12,0,{clearcoat:1,clearcoatRoughness:.06,sheen:.3});
  const b=mesh(SPH,m,[0,len+1.0,0],[.82,1.0,.82],g);b.userData.balloon=true;
  mesh(new THREE.ConeGeometry(.15,.3,14),m,[0,len-.05,0],[1,1,1],g).rotation.x=Math.PI;
  mesh(SPH,M('#fff',.1,0,{emissive:'#ffffff',emissiveIntensity:.6}),[-.32,len+1.5,.55],[.12,.22,.07],g).castShadow=false;
  const cur=new THREE.CatmullRomCurve3([new THREE.Vector3(0,len-.15,0),new THREE.Vector3(.12,len*.7,0),new THREE.Vector3(-.12,len*.35,0),new THREE.Vector3(0,0,0)]);
  const s=new THREE.Mesh(new THREE.TubeGeometry(cur,24,.018,6),M('#ffffff',.6));s.castShadow=false;g.add(s);
  return g;
}
export function makeCloud(s=1){const g=new THREE.Group(),m=M('#ffffff',.9,0,{clearcoat:0,emissive:'#dfeeff',emissiveIntensity:.35});
  for(const [x,y,r] of [[0,0,1],[1.1,-.15,.8],[-1.1,-.2,.75],[.4,.5,.75],[-.5,.4,.6]])mesh(SPH,m,[x,y,0],[r*1.2,r*.85,r*.9],g).castShadow=false;g.scale.setScalar(s);return g}
export function makeTree(s=1,c='#3fae3a'){const g=new THREE.Group();mesh(new THREE.CylinderGeometry(.25,.34,1.8,14),M('#8a5a2b'),[0,.9,0],[1,1,1],g);
  mesh(SPH,M(c,.8),[0,2.7,0],[1.25,1.2,1.25],g);mesh(SPH,M('#58cc4c',.8),[.55,3.2,.2],[.85,.8,.85],g);g.scale.setScalar(s);return g}
export function makeFlower(c='#ff7ab0',s=1){const g=new THREE.Group();mesh(new THREE.CylinderGeometry(.04,.05,.7,8),M('#3da83a'),[0,.35,0],[1,1,1],g);
  for(let i=0;i<5;i++){const a=i/5*Math.PI*2;mesh(SPH,M(c,.6),[Math.cos(a)*.18,.75,Math.sin(a)*.18],[.14,.1,.14],g)}mesh(SPH,M('#ffd23f',.5),[0,.78,0],[.1,.1,.1],g);g.scale.setScalar(s);return g}
export function makeStar(c='#ffd23f',s=1){const sh=new THREE.Shape();for(let i=0;i<10;i++){const r=i%2?.45:1,a=i/10*Math.PI*2+Math.PI/2;i?sh.lineTo(Math.cos(a)*r,Math.sin(a)*r):sh.moveTo(Math.cos(a)*r,Math.sin(a)*r)}sh.closePath();
  const g=new THREE.ExtrudeGeometry(sh,{depth:.35,bevelEnabled:true,bevelThickness:.12,bevelSize:.1,bevelSegments:4});g.center();const o=mesh(g,M(c,.3,0,{emissive:c,emissiveIntensity:.25}));o.scale.setScalar(s);return o}

// ---------------- dunya ----------------
function skyTex(top,bot){const c=document.createElement('canvas');c.width=4;c.height=256;const g=c.getContext('2d'),gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,top);gr.addColorStop(1,bot);g.fillStyle=gr;g.fillRect(0,0,4,256);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t}
export function meadow(w,{sky=['#4aa8ff','#e3f5ff'],ground='#7fd653',seed=1,hills=true,trees=true,flowers=14,sun=true,clouds=3,fog='#d6efff'}={}){
  const S=w.scene;S.background=skyTex(sky[0],sky[1]);S.fog=new THREE.Fog(fog,28,80);
  let r=seed*9301+49297;const rnd=()=>((r=(r*9301+49297)%233280)/233280);
  const gr=mesh(new THREE.CircleGeometry(80,64),M(ground,.95,0,{clearcoat:0}));gr.rotation.x=-Math.PI/2;gr.castShadow=false;S.add(gr);
  if(hills)for(const [x,z,s,c] of [[-22,-26,12,'#6cc94a'],[14,-32,16,'#5fbf44'],[34,-18,11,'#72d04e'],[-4,-40,18,'#66c648'],[-40,-12,13,'#6cc94a']])mesh(SPH,M(c,.95,0,{clearcoat:0}),[x,-s*.55,z],[s*1.4,s,s*1.2],S);
  if(trees)for(const [x,z,s] of [[-13,-9,1.6],[-8,-14,1.3],[11,-10,1.8],[17,-5,1.3],[-18,-4,1.5],[6,-16,1.4]]){const tr=makeTree(s);tr.position.set(x,0,z);S.add(tr)};
  for(let i=0;i<flowers;i++){const f=makeFlower(['#ff7ab0','#ffd23f','#ffffff','#b58cff','#ff8a5c'][i%5],1+rnd()*.5);f.position.set((rnd()-.5)*36,0,-2-rnd()*10+ (i%3==0?7:0));f.rotation.y=rnd()*6;S.add(f)}
  const cl=[];for(let i=0;i<clouds;i++){const c=makeCloud(1.4+rnd());c.position.set(-18+i*14+rnd()*4,11+rnd()*4,-20-rnd()*8);S.add(c);cl.push(c)}w.clouds=cl;
  if(sun){const sp=mesh(SPH,new THREE.MeshBasicMaterial({color:'#fff3a0',fog:false}),[16,15,-30],[2.2,2.2,2.2],S);sp.castShadow=false;
    const cv=document.createElement('canvas');cv.width=cv.height=128;const g=cv.getContext('2d'),rg=g.createRadialGradient(64,64,0,64,64,64);rg.addColorStop(0,'rgba(255,240,150,.9)');rg.addColorStop(1,'rgba(255,240,150,0)');g.fillStyle=rg;g.fillRect(0,0,128,128);
    const spr=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(cv),fog:false,depthWrite:false}));spr.scale.set(16,16,1);spr.position.copy(sp.position);S.add(spr)}
  return w;
}
export function lights(w,{sun='#fff3d6',si=2.2,hemi=['#cfe9ff','#8ad66a'],hi=.7,env=.4,pos=[-6,12,9]}={}){
  const S=w.scene,d=new THREE.DirectionalLight(sun,si);d.position.set(...pos);d.castShadow=true;d.shadow.mapSize.set(1024,1024);
  Object.assign(d.shadow.camera,{left:-12,right:12,top:12,bottom:-12,near:1,far:45});d.shadow.radius=4;d.shadow.bias=-.0004;d.shadow.normalBias=.02;S.add(d);S.add(new THREE.HemisphereLight(hemi[0],hemi[1],hi));
  S.environment=w.envTex;S.environmentIntensity=env;w.sun=d;return w;
}

// ---------------- 2D bindirme ----------------
export const FONT='bold {S}px "DejaVu Sans","Noto Sans",Arial,sans-serif';
export function T(g,str,x,y,size,fill='#fff',stroke='#fff',lw=0,align='center'){g.font=FONT.replace('{S}',size);g.textAlign=align;g.textBaseline='middle';g.lineJoin='round';
  if(lw){g.lineWidth=lw;g.strokeStyle=stroke;g.strokeText(str,x,y)}g.fillStyle=fill;g.fillText(str,x,y)}
export function RT(g,str,x,y,size,cols,lw=12,stroke='#fff'){g.font=FONT.replace('{S}',size);const tw=g.measureText(str).width;let cx=x-tw/2,k=0;g.textAlign='left';
  for(const ch of str){const cw=g.measureText(ch).width;if(ch!==' '){g.textBaseline='middle';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle=stroke;g.strokeText(ch,cx,y);g.fillStyle=cols[k++%cols.length];g.fillText(ch,cx,y)}cx+=cw}}
export function RR(g,x,y,w,h,r,fill,stroke,lw=8){g.beginPath();g.roundRect(x-w/2,y-h/2,w,h,r);g.fillStyle=fill;g.fill();if(lw){g.lineWidth=lw;g.strokeStyle=stroke;g.stroke()}}
export const RAINBOW=['#FF4D6D','#FF9F1C','#F5C400','#2EC27E','#2E9BFF','#9B5DE5'];
export function mouthAmt(t,cues,lens){for(let i=0;i<cues.length;i++)if(t>=cues[i]&&t<cues[i]+lens[i])return .45+.4*Math.abs(Math.sin(t*15));return 0}
export function camKeys(w,t,keys){let a=keys[0],b=keys[keys.length-1];if(t<=a.t)b=a;else if(t>=b.t)a=b;else for(let i=0;i<keys.length-1;i++)if(t>=keys[i].t&&t<=keys[i+1].t){a=keys[i];b=keys[i+1];break}
  const k=a===b?0:sstep(a.t,b.t,t),p=a.p.map((v,i)=>lerp(v,b.p[i],k)),l=a.l.map((v,i)=>lerp(v,b.l[i],k)),f=lerp(a.f||30,b.f||30,k);
  w.cam.position.set(p[0]+Math.sin(t*.6)*.06,p[1]+Math.sin(t*.8)*.04,p[2]);w.cam.lookAt(l[0],l[1],l[2]);w.cam.fov=f;w.cam.updateProjectionMatrix()}

// ---------------- motor ----------------
export function makeEngine(W,H,opt={}){
  const canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;
  const R=new THREE.WebGLRenderer({canvas,antialias:opt.aa!==0,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);
  R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.NeutralToneMapping;R.toneMappingExposure=1.0;R.outputColorSpace=THREE.SRGBColorSpace;
  const envTex=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
  const ov=document.createElement('canvas');ov.width=W;ov.height=H;const g=ov.getContext('2d');
  const out=document.createElement('canvas');out.width=W;out.height=H;const og=out.getContext('2d');
  let cur=null,w=null;
  return {R,W,H,
    load(sc,params={}){w={scene:new THREE.Scene(),cam:new THREE.PerspectiveCamera(30,W/H,3,140),g,W,H,envTex,params,o:{}};sc.build(w,params);cur=sc},
    frame(t,dur,cues,lens){g.clearRect(0,0,W,H);cur.frame(w,t,dur,cues,lens);R.render(w.scene,w.cam);
      og.drawImage(canvas,0,0);og.drawImage(ov,0,0);
      const fc=cur.fade||'#ffffff',a=Math.max(1-t/.45,(t-(dur-.35))/.35,0);if(a>0){og.globalAlpha=clamp(a);og.fillStyle=fc;og.fillRect(0,0,W,H);og.globalAlpha=1}
      return out.toDataURL('image/jpeg',.94).slice(23)},_w(){return w}};
}
