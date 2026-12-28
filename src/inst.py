import hashlib,json
from gen import CSS,B,T,path
h=lambda f:hashlib.sha256(open('out/pocket/'+f,'rb').read()).hexdigest()
kb=lambda f:round(len(open('out/pocket/'+f,'rb').read())/1024)
def dl(f,l): return f'<a class="b" href="/pocket/{f}" download>{l} ({kb(f)} KB)</a><p class="s">SHA-256: <code>{h(f)}</code></p>'
t='Install BoProfit Pocket on Android, iPhone, BlackBerry, KaiOS or Linux'
d='A free offline profit calculator for small shops. 30 KB Android app with no permissions, a one-file version for any computer, a Linux package and a terminal version.'
ld={"@context":"https://schema.org","@type":"SoftwareApplication","name":"BoProfit Pocket","operatingSystem":"Android 4.1+, iOS, BlackBerry, KaiOS, Linux, Windows, macOS","applicationCategory":"BusinessApplication","softwareVersion":"1.0","fileSize":f"{kb('boprofit-pocket.apk')}KB","downloadUrl":B+"/pocket/boprofit-pocket.apk","url":B+"/pocket/install","license":"https://opensource.org/license/mit","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":{"@type":"Organization","name":"BoProfit","url":B+"/"}}
langs=' &nbsp; '.join(f'<a href="{path(l)}" hreflang="{l}" lang="{l}">{T[l]["name"]}</a>' for l in T)
o=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{B}/pocket/install"><link rel="icon" href="/pocket/icon-192.png"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:image" content="{B}/pocket/icon-512.png"><meta name="theme-color" content="#006b3f"><script type="application/ld+json">{json.dumps(ld)}</script><style>{CSS}main{{max-width:640px}}code{{word-break:break-all;font-size:13px}}pre{{background:#eee;padding:10px;overflow:auto;font-size:14px}}</style></head><body><main>
<p class="s"><a href="/pocket">Open the calculator now</a></p>
<h1>Put the shop profit calculator on your phone or computer</h1>
<p>It is free, it works without internet and it asks for no account. Your numbers stay on your device. Pick your device below.</p>
<h2>Android phone or tablet</h2><p>Quick way: open <a href="/pocket">boprofit.com/pocket</a> in Chrome, open the menu and choose “Add to Home screen”.</p>
<p>Or install the app file. It is made for Android 4.1 and newer and has no permissions, so it cannot go online. Android will ask you to allow installs from your browser.</p>{dl('boprofit-pocket.apk','Download the Android app')}
<p class="s">To give it to a friend without internet, send the file by Bluetooth, Quick Share or a memory card.</p>
<h2>iPhone and iPad</h2><p>Open <a href="/pocket">boprofit.com/pocket</a> in Safari, tap Share, then “Add to Home Screen”.</p>
<h2>BlackBerry</h2><p>Open <a href="/pocket">boprofit.com/pocket</a> in the BlackBerry browser. BlackBerry phones with Android use the app file above. BlackBerry 10 can open many Android 4 app files too, but we have not tested this one there.</p>
<h2>KaiOS and other button phones</h2><p>Open boprofit.com/pocket in the phone browser and pin the page to your apps menu if your phone offers it. The screen fits 240 pixels and every step works with the arrow keys. It is built to work in Opera Mini as well. If something does not work on your phone, tell us the model at support@boprofit.com.</p>
<h2>Linux</h2><p>Debian, Ubuntu, Mint, Raspberry Pi OS:</p>{dl('boprofit-pocket.deb','Download the .deb package')}
<pre>sudo apt install ./boprofit-pocket.deb
boprofit-pocket 250 20 450 18 1500</pre><p>Any other Linux, macOS or Termux: a small script for the terminal, readable in one minute.</p>{dl('boprofit-pocket.sh','Download the terminal version')}
<h2>Any computer, school or cyber café</h2><p>One web page in one file, in {len(T)} languages. Copy it to a USB stick and open it in any browser.</p>{dl('boprofit-pocket.html','Download the one-file version')}
<h2>You may copy it</h2><p>The app is free under the MIT licence. Trade schools, market associations, NGOs and phone shops may share it, print it in a lesson or preinstall it. No permission needed.</p>
<h2>Languages</h2><p>{langs}</p><p class="s">Translations were made with AI. If a sentence sounds wrong in your language, write to <a href="mailto:support@boprofit.com">support@boprofit.com</a> and we will fix it.</p>
<p class="s"><a href="/ai-visibility?utm_source=pocket&amp;utm_medium=install">Do you have a website? Check free if ChatGPT can read it</a></p><p class="s"><a href="/">BoProfit</a></p></main></body></html>'''
open('out/pocket/install.html','w',encoding='utf-8').write(o)
