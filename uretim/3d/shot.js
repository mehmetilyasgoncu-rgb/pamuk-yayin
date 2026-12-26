const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1280,height:720}});p.on('console',m=>console.log('C:',m.text()));p.on('pageerror',e=>console.log('E:',e.message));
const t=Date.now();await p.goto('http://localhost:8765/index.html');await p.waitForFunction('window.__ready',{timeout:120000});
console.log('first render ms',await p.evaluate('window.__ms'),'total',Date.now()-t);
await p.screenshot({path:'/home/claude/work/d3/test.png'});await b.close()})();
