import json,html,os,sys,struct,zlib
from t import T
M='support@boprofit.com'; B='https://boprofit.com'; e=html.escape
RTL={'ar','ur'}
CSS='''*{box-sizing:border-box}body{margin:0;background:#fff;color:#000;font:17px/1.4 Arial,"Noto Sans",sans-serif}main{max-width:480px;margin:0 auto;padding:12px}h1{font-size:23px;line-height:1.2;margin:6px 0}p{margin:8px 0}label{display:block;margin:12px 0 0;font-weight:bold}input,select,button{font:inherit;width:100%;padding:11px;border:2px solid #000;background:#fff;color:#000;border-radius:0}input:focus,button:focus,a:focus,select:focus{outline:4px solid #f5b400}button,.b{display:block;margin:12px 0 0;font-weight:bold;text-align:center;cursor:pointer;text-decoration:none;color:#000}.go{background:#006b3f;color:#fff;border-color:#006b3f}.b{border:2px solid #000;padding:11px}#r{margin:18px 0;border:2px dashed #000;border-width:2px 0;padding:10px 0}#r p,li{overflow:hidden}#r b,li b{float:right}[dir=rtl] #r b,[dir=rtl] li b{float:left}.big{font-size:24px}b,strong{direction:ltr;unicode-bidi:embed;unicode-bidi:isolate;white-space:nowrap}input,select{font-weight:normal!important}.bad{color:#a30000;font-weight:bold}ul{list-style:none;padding:0;margin:8px 0}li{padding:7px 0;border-bottom:1px solid #999}h2{font-size:19px;margin:22px 0 4px}small,.s{font-size:15px}a{color:#00509d}.h{display:none}'''
JS='''(function(){var AS={zh:1,ja:1,ko:1,th:1},d=document,$=function(i){return d.getElementById(i)},last=null;
function num(s){s=String(s||"");var o="",i,c;for(i=0;i<s.length;i++){c=s.charCodeAt(i);
if(c>=0x660&&c<=0x669)c-=0x630;else if(c>=0x6F0&&c<=0x6F9)c-=0x6C0;else if(c>=0x966&&c<=0x96F)c-=0x936;else if(c>=0x9E6&&c<=0x9EF)c-=0x9B6;else if(c==0x66B)c=46;
o+=String.fromCharCode(c)}o=o.replace(/[^0-9.,]/g,"");var a=o.lastIndexOf(","),b=o.lastIndexOf("."),p=Math.max(a,b);
if(p>-1){var t=o.length-p-1,m=o.split(o.charAt(p)).length>2;if((a>-1&&b>-1&&!m)||(!m&&t!=3))o=o.slice(0,p).replace(/[.,]/g,"")+"."+o.slice(p+1);else o=o.replace(/[.,]/g,"")}
return parseFloat(o)||0}
function f(n){var s=n<0?"-":"",x=(Math.round(Math.abs(n)*100)/100),a=String(x).split(".");if(x===0)s="";a[0]=a[0].replace(/\\B(?=(\\d{3})+$)/g," ");if(a[1]&&a[1].length==1)a[1]+="0";return s+a.join(".")}
function T(k){return L[cur][k]}
function calc(){var c=num($("buy").value)+num($("extra").value),s=num($("sell").value),q=num($("qty").value),y=num($("daily").value),o=s-c;
$("r").className=s?"":"h";if(!s){last=null;return}
$("o1").innerHTML=f(o);$("o2").innerHTML=(Math.round(o/s*1000)/10)+"%";$("o3").innerHTML=f(o*q-y);$("o3").className=o*q-y<0?"bad":"";
var t="";if(o<=0)t='<span class="bad">'+T("loss")+"</span>";else if(y)t=T("need").replace("{n}","<strong>"+f(Math.ceil(y/o-1e-9))+"</strong>");
$("o4").innerHTML=t;$("o5").innerHTML=o>0?T("disc").replace("{n}","<strong>"+f(s*.9-c)+"</strong>"):"";
var n=$("item").value;last={n:n.slice(0,40),p:o*q-y};
$("wa").href="https://wa.me/?text="+encodeURIComponent((n?n+"\\n":"")+T("one")+": "+f(o)+"\\n"+T("margin")+": "+(Math.round(o/s*1000)/10)+"%\\n"+T("today")+": "+f(o*q-y)+"\\n\\nhttps://boprofit.com/pocket/"+cur+"?utm_source=whatsapp&utm_medium=share");
/* WhatsApp is rare in China, Japan, Korea and Thailand: there the button opens the share menu of the phone, or LINE */
if(AS[cur]){var m=decodeURIComponent($("wa").href.split("text=")[1]).replace(/utm_source=whatsapp/,"utm_source=share-"+cur);$("wa").href=cur=="ja"||cur=="th"?"https://line.me/R/share?text="+encodeURIComponent(m):"#wa";$("wa").onclick=function(ev){if(navigator.share){ev.preventDefault();navigator.share({text:m})["catch"](function(){})}else if(cur=="zh"||cur=="ko"){ev.preventDefault();var t=d.createElement("textarea");t.value=m;d.body.appendChild(t);t.select();try{d.execCommand("copy");$("wa").innerHTML="\u2713 "+(cur=="zh"?"\u5df2\u590d\u5236":"\ubcf5\uc0ac\ub428")}catch(x){}d.body.removeChild(t)}}}else $("wa").onclick=null}
function get(){try{return JSON.parse(localStorage.getItem("bp_days"))||[]}catch(x){return[]}}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;")}
function show(){var a=get(),h="",t=0,i;for(i=0;i<a.length;i++){t+=a[i].p;h+="<li>"+esc(a[i].d)+" "+esc(a[i].n||"")+"<b>"+f(a[i].p)+"</b></li>"}
if(a.length)h+="<li><strong>"+T("total")+"</strong><b>"+f(t)+"</b></li>";$("days").innerHTML=h;$("hist").className=a.length?"":"h"}
$("f").onsubmit=function(){calc();return false};
$("save").onclick=function(){calc();if(!last)return;var a=get(),n=new Date(),z=function(x){return(x<10?"0":"")+x};a.unshift({d:n.getFullYear()+"-"+z(n.getMonth()+1)+"-"+z(n.getDate()),n:last.n,p:last.p});try{localStorage.setItem("bp_days",JSON.stringify(a.slice(0,30)))}catch(x){}show()};
$("clear").onclick=function(){var i,q=["item","buy","extra","sell","qty","daily"];for(i=0;i<q.length;i++)$(q[i]).value="";calc();$("item").focus()};
$("lang").onchange=function(){GO(this.value)};BOOT;show();
if("serviceWorker" in navigator&&location.protocol=="https:")navigator.serviceWorker.register("/pocket-sw.js",{scope:"/pocket"})})()'''
def body(l,t):
    n='inputmode="decimal" autocomplete="off"'
    fld=lambda i,a: f'<label><span data-t="{i}">{e(t[i])}</span><input id="{i}" {a}></label>'
    opt=''.join(f'<option value="{x}"{" selected" if x==l else ""}>{T[x]["name"]}</option>' for x in T)
    return f'''<main><label class="s"><span data-t="menu">{t['menu']}</span><select id="lang">{opt}</select></label>
<h1 data-t="title">{e(t['title'])}</h1><p data-t="lead">{e(t['lead'])}</p>
<noscript><p class="bad">{e(t['noscript'])}</p></noscript>
<form id="f" action="#">{fld('item','autocomplete="off" maxlength="40"')}{fld('buy',n)}{fld('extra',n)}{fld('sell',n)}{fld('qty',n)}{fld('daily',n)}
<button class="go" type="submit" data-t="calc">{t['calc']}</button></form>
<div id="r" class="h" aria-live="polite"><p class="big"><b id="o1"></b><span data-t="one">{e(t['one'])}</span></p><p><b id="o2"></b><span data-t="margin">{t['margin']}</span></p><p><b id="o3"></b><span data-t="today">{e(t['today'])}</span></p><p id="o4"></p><p id="o5"></p>
<a class="b" id="wa" href="https://wa.me/" rel="noopener" data-t="wa">{t['wa']}</a><button type="button" id="save" data-t="save">{t['save']}</button><button type="button" id="clear" data-t="clear">{t['clear']}</button></div>
<div id="hist" class="h"><h2 data-t="days">{t['days']}</h2><ul id="days"></ul></div>
<p class="s" data-t="offline">{e(t['offline'])}</p><p class="s" data-t="advice">{e(t['advice'])}</p>
<p class="s"><a href="{B}/pocket/install" data-t="install">{e(t['install'])}</a></p>
<p class="s"><a href="{B}/ai-visibility?utm_source=pocket&amp;utm_medium=tool" data-t="check">{e(t['check'])}</a></p>
<p class="s" id="ai">{e(t['ai']).replace('{m}',f'<a href="mailto:{M}">{M}</a>')}</p><p class="s"><a href="{B}/">BoProfit</a></p></main>'''
RK=['one','margin','today','need','loss','disc','total']
path=lambda l:'/pocket' if l=='en' else f'/pocket/{l}'
ALT=''.join(f'<link rel="alternate" hreflang="{l}" href="{B}{path(l)}">' for l in T)+f'<link rel="alternate" hreflang="x-default" href="{B}/pocket">'
def web(l):
    t=T[l]; ld={"@context":"https://schema.org","@type":"WebApplication","name":"BoProfit Pocket","alternateName":t['title'],"url":B+path(l),"inLanguage":l,"applicationCategory":"BusinessApplication","operatingSystem":"Android, HarmonyOS, iOS, BlackBerry, KaiOS, Linux, ChromeOS, FreeBSD, Haiku, Windows, macOS","description":t['lead'],"isAccessibleForFree":True,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":{"@type":"Organization","name":"BoProfit","url":B+"/"}}
    js=JS.replace('GO(this.value)','location.href="/pocket"+(this.value=="en"?"":"/"+this.value)').replace('BOOT','')
    return f'''<!doctype html><html lang="{l}"{' dir="rtl"' if l in RTL else ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t['title'])} | BoProfit Pocket</title><meta name="description" content="{e(t['lead'])} {e(t['offline'])}"><link rel="canonical" href="{B}{path(l)}">{ALT}<meta name="theme-color" content="#006b3f"><link rel="manifest" href="/pocket/{l}.webmanifest"><link rel="icon" href="/pocket/icon-192.png"><link rel="apple-touch-icon" href="/pocket/icon-192.png"><meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['lead'])}"><meta property="og:image" content="{B}/pocket/icon-512.png"><meta property="og:url" content="{B}{path(l)}"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><style>{CSS}</style></head><body>{body(l,t)}<script>var cur="{l}",L={{"{l}":{json.dumps({k:t[k] for k in RK},ensure_ascii=False)}}};{js}</script></body></html>'''
def single():
    t=T['en']; keys=[k for k in t if k not in('name','noscript')]
    js=JS.replace('GO(this.value)','setL(this.value);calc();show()').replace('BOOT','''function setL(l){cur=L[l]?l:"en";try{localStorage.setItem("bp_lang",cur)}catch(x){}var a=d.querySelectorAll("[data-t]"),i;for(i=0;i<a.length;i++)a[i].innerHTML=esc(T(a[i].getAttribute("data-t")));$("ai").innerHTML=esc(T("ai")).replace("{m}",'<a href="mailto:support@boprofit.com">support@boprofit.com</a>');d.documentElement.dir=cur=="ar"||cur=="ur"?"rtl":"ltr";d.documentElement.lang=cur;$("lang").value=cur}
var s=null;try{s=localStorage.getItem("bp_lang")}catch(x){}var nl=(navigator.language||"en").toLowerCase().split("-")[0];if(nl=="tl")nl="fil";if(nl=="in")nl="id";setL(s||nl)''')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BoProfit Pocket</title><style>{CSS}</style></head><body>{body('en',t)}<script>var cur="en",L={json.dumps({l:{k:v[k] for k in keys} for l,v in T.items()},ensure_ascii=False)};{js}</script></body></html>'''
def icon(n):
    from PIL import Image,ImageDraw
    s=4;im=Image.new('RGB',(n*s,n*s),'#006b3f');d=ImageDraw.Draw(im);u=n*s/100
    d.polygon([(27*u,18*u),(73*u,18*u),(73*u,80*u)]+[((73-46*i/6)*u,(80 if i%2==0 else 73)*u) for i in range(1,7)],fill='#fff')
    for y,w in((30,30),(40,22)): d.rectangle([35*u,y*u,(35+w)*u,(y+4)*u],fill='#006b3f')
    d.rectangle([35*u,54*u,65*u,62*u],fill='#f5b400')
    im.resize((n,n),Image.LANCZOS).save(f'out/pocket/icon-{n}.png')
os.makedirs('out/pocket',exist_ok=True)
for l in T:
    open(f'out/pocket/{l}.html','w',encoding='utf-8').write(web(l))
    json.dump({"name":T[l]['title'],"short_name":"Pocket","id":path(l),"start_url":path(l)+"?utm_source=pwa","scope":"/pocket","display":"standalone","lang":l,"dir":"rtl" if l in RTL else "ltr","background_color":"#ffffff","theme_color":"#006b3f","description":T[l]['lead'],"icons":[{"src":f"/pocket/icon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":"any maskable"} for n in(192,512)]},open(f'out/pocket/{l}.webmanifest','w'),ensure_ascii=False)
open('out/pocket/boprofit-pocket.html','w',encoding='utf-8').write(single())
for n in(56,112,192,512): icon(n)
open('out/pocket-sw.js','w').write('''var C="pocket-3";
self.addEventListener("install",function(e){self.skipWaiting()});
self.addEventListener("activate",function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.filter(function(x){return x.indexOf("pocket-")===0&&x!==C}).map(function(x){return caches.delete(x)}))}).then(function(){return self.clients.claim()}).then(function(){return self.clients.matchAll()}).then(function(w){return caches.open(C).then(function(c){return Promise.all(w.map(function(x){return c.add(x.url.split("?")[0].split("#")[0]).catch(function(){})}))})}))});
self.addEventListener("fetch",function(e){var u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin||u.pathname.indexOf("/pocket")!==0||/\\.(apk|deb|zip|pdf)$/.test(u.pathname))return;var key=u.origin+u.pathname;
e.respondWith(fetch(e.request).then(function(r){if(r.ok){var x=r.clone();caches.open(C).then(function(c){c.put(key,x)})}return r}).catch(function(){return caches.match(key)}))});
''')
if __name__=='__main__':
    import gzip
    for f in('en.html','bn.html','boprofit-pocket.html'): b=open('out/pocket/'+f,'rb').read(); print(f,len(b),len(gzip.compress(b)))
