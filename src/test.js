const {chromium}=require('playwright');const http=require('http'),fs=require('fs');
const s=http.createServer((q,r)=>{let p=q.url.split('?')[0];if(p=='/pocket')p='/pocket/en';let f='out'+p;if(!/\.\w+$/.test(f))f+='.html';if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.setHeader('content-type',/js$/.test(f)?'text/javascript':/html$/.test(f)?'text/html;charset=utf-8':/manifest$/.test(f)?'application/manifest+json':'image/png');r.end(fs.readFileSync(f))}).listen(8123);
(async()=>{const b=await chromium.launch();const er=[];
const run=async(u,vp,v,shot)=>{const c=await b.newContext({viewport:vp,locale:'sw-KE'});const p=await c.newPage();p.on('pageerror',e=>er.push(u+e));await p.goto(u);for(const[k,x]of Object.entries(v))await p.fill('#'+k,x);await p.click('.go');const o=await p.evaluate(()=>['o1','o2','o3','o4','o5'].map(i=>document.getElementById(i).innerText).join(' | ')+' W'+(document.documentElement.scrollWidth-innerWidth)+' '+document.documentElement.lang);await p.click('#save');if(shot)await p.screenshot({path:shot,fullPage:true});console.log(u.slice(-22),o,await p.evaluate(()=>document.getElementById('hist').innerText.replace(/\n/g,' ').slice(0,60)));return c};
const H='http://localhost:8123/pocket';
await run(H,{width:360,height:640},{item:'Phone case',buy:'250',extra:'20',sell:'450',qty:'18',daily:'1,500'},'s1.png');
await run(H+'/ar',{width:360,height:640},{buy:'٢٥٠',sell:'٤٥٠٫٥',qty:'۱۸',daily:'1500'},'s2.png');
await run(H+'/hi',{width:240,height:320},{buy:'२५०',sell:'२००',qty:'5'},'s3.png');
await run('file://'+process.cwd()+'/out/pocket/boprofit-pocket.html',{width:360,height:640},{item:'<b>x',buy:'1.250,50',extra:'0',sell:'2 000',qty:'3',daily:'1.500'},'s4.png');
for(const l of require('fs').readdirSync('out/pocket').filter(f=>/^\w{2,3}\.html$/.test(f)))await run(H+'/'+l.replace('.html',''),{width:320,height:480},{buy:'1',sell:'2',qty:'1',daily:'9'});
const c=await b.newContext();const p=await c.newPage();await p.goto(H);await p.evaluate(()=>1);console.log('errors',er);await b.close();s.close()})()
