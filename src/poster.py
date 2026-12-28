import segno,io,html,subprocess,os,sys
from t import T
X={
'en':('What do you really keep?','You sell one bag for 450.',['You paid','Bag and transport'],'You keep','Free shop calculator. Works without internet.','Scan with your phone camera','No account. Your numbers stay on your phone.'),
'sw':('Unabaki na kiasi gani kweli?','Unauza mfuko mmoja kwa 450.',['Ulinunua kwa','Mfuko na usafiri'],'Unabaki na','Kikokotoo cha bure cha duka. Hufanya kazi bila intaneti.','Skani kwa kamera ya simu','Hakuna akaunti. Namba zako zinabaki kwenye simu yako.'),
'fr':('Combien vous reste-t-il vraiment\u00a0?','Vous vendez un sac à 450.',['Achat','Emballage et transport'],'Il vous reste','Calculateur gratuit pour commerçants. Sans internet.','Scannez avec l’appareil photo','Sans compte. Vos chiffres restent sur votre téléphone.'),
'pt':('Quanto sobra mesmo para você?','Você vende uma bolsa por 450.',['Você pagou','Embalagem e transporte'],'Sobra','Calculadora grátis para lojistas. Funciona sem internet.','Aponte a câmera do celular','Sem conta. Seus números ficam no seu telefone.'),
'es':('¿Cuánto te queda de verdad?','Vendes un bolso a 450.',['Pagaste','Empaque y transporte'],'Te queda','Calculadora gratis para tiendas. Funciona sin internet.','Escanea con la cámara del teléfono','Sin cuenta. Tus números se quedan en tu teléfono.'),
'hi':('असल में कितना बचता है?','आप एक बैग 450 में बेचते हैं।',['खरीद कीमत','थैली और ढुलाई'],'आपके पास बचता है','दुकान का मुफ़्त कैलकुलेटर। बिना इंटरनेट चलता है।','फ़ोन के कैमरे से स्कैन करें','कोई खाता नहीं। आपके आँकड़े आपके फ़ोन में रहते हैं।'),
}
X['sw']=('Unabaki na kiasi gani kweli?','Unauza begi moja kwa 450.',['Ulinunua kwa','Mfuko na usafiri'],*X['sw'][3:])
def page(l):
    q,a,c,k,f,s,n=X[l]; u=f'https://boprofit.com/pocket{"" if l=="en" else "/"+l}?utm_source=poster'
    b=io.BytesIO(); segno.make(u,error='m').save(b,kind='svg',xmldecl=False,svgns=True,border=0,dark='#000',omitsize=True); svg=b.getvalue().decode()
    e=html.escape
    return f'''<section lang="{l}"><h1>{e(q)}</h1><div class="r"><p class="a">{e(a)}</p><p><span>{e(c[0])}</span><b>−250</b></p><p><span>{e(c[1])}</span><b>−20</b></p><p class="k"><span>{e(k)}</span><b>180</b></p></div>
<div class="q"><div class="qr">{svg}</div><div><p class="f">{e(f)}</p><p class="s">{e(s)}</p><p class="u">boprofit.com/pocket{"" if l=="en" else "/"+l}</p></div></div><footer>{e(n)} BoProfit Pocket, MIT.</footer></section>'''
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font-family:Arial,"Noto Sans","Lohit Devanagari",sans-serif;color:#000;background:#fff}section{width:210mm;height:297mm;padding:16mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}h1{font-size:62pt;line-height:1.04;letter-spacing:-.02em;min-height:52mm}.r{margin-top:9mm;border-top:1.2mm dashed #000;border-bottom:1.2mm dashed #000;padding:7mm 0}.r p{display:flex;justify-content:space-between;gap:8mm;font-size:23pt;padding:2mm 0}.r .a{font-size:26pt;font-weight:bold}.r .k{font-size:34pt;background:#006b3f;color:#fff;padding:5mm 6mm;margin-top:4mm;align-items:center}.r .k b{font-size:58pt;line-height:1}.q{display:flex;gap:11mm;margin-top:auto;align-items:center}.qr{flex:0 0 78mm}.qr svg{width:78mm;height:78mm;display:block}.f{font-size:21pt;font-weight:bold;line-height:1.25}.s{font-size:16pt;margin-top:5mm}.u{font-size:17pt;font-weight:bold;margin-top:3mm;color:#006b3f}footer{font-size:10.5pt;margin-top:8mm}'''
for l in X:
    h=f'<!doctype html><html lang="{l}"><meta charset="utf-8"><title>BoProfit Pocket poster ({T[l]["name"]})</title><style>{CSS}</style><body>{page(l)}</body></html>'
    open(f'post/{l}.html','w').write(h)
