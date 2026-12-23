# Vyrobí samostatný web (bez prostředí Claude) do ../static/site
import re, os, shutil, subprocess, sys
OUT='../static/site'
src=open('../project/Main.dc.html',encoding='utf-8').read()
BLOB={'e6aea9d4d23861cf72fa9857281cd790':'medaile.png','3eb5f43aeebdc675b76a10e26dc6ba17':'logo.png',
'94627f99185075f32ce94c4d9c2a47f4':'erb_prusko.png','97ee4317dd524172e0f85ab42c10230d':'erb_rakousko.png',
'bbb8964a52d42c01ea25a84643a46152':'pecet_prusko.png','ebd70665c0f8c265e58b6094d2f7155f':'pecet_rakousko.png',
'a618a33f444a51b05b766d5aaf4d7ae2':'mapa_kravare.jpg','15ef90563e45b26e1291b56ffdab54e7':'mapa_hlucin.jpg',
'08247da6ed30d20f5ee95ce3e801f52d':'kazani.png','0942922a21f2eca19386e1267cdcfd1e':'kazani_titul.jpg',
'8bdcfa16ba91f74736e77aba5bc89592':'papir.jpg','32f78900215338278f30c0aa798ccb38':'sloup.png',
'05c5d21d69b0992fdecdec918d8e0030':'logo_text.png','d0d0d0d0d0d0d0d0d0d0d0d0d0d0d0d0':'erb_dorsch.jpg','ce0ce0ce0ce0ce0ce0ce0ce0ce0ce0ce':'cedule_rakouska.jpg','5e5e5e5e5e5e5e5e5e5e5e5e5e5e5e5e':'portret_nusler.jpg','8de3ee839b8d0f7f0936d683ba80c7e2':'portret_mt.jpg',
'cb02e58c6dccfc91a41337113e435c5c':'portret_f2.jpg','60959e72b2591781d01675aaba017ddb':'video_2026.jpg','0c5bacb9a44c4af599250c6ad4aa78c6':'smlouva_1742_titul.jpg','6a9b0782dedb982a07b4ac2a6cc8abf1':'mapa_speciale_delineation_1782.jpg','595251387f91b8be0dcc5ecaecf9ce52':'znak_ludgerovice.png','33f441de3b011155a57c605d2a2b1554':'znak_kozmice.png','4e665bce290f0d7b984663920be18cbc':'znak_kravare.png','51ff31fc649a19596760082e8389988f':'znak_chlebicov.png','45e260de5941c6773a35ab97d71c861f':'znak_bolatice.png','602544f68bd7b01f24158b6634f42293':'znak_slezska_ostrava.png'}
used=set()
def rb(m):
    f=BLOB[m.group(1)]; used.add(f); return 'img/'+f
src=re.sub(r'/_blob/([0-9a-f]{32})',rb,src)
body=src[src.index('<x-dc>')+6:src.index('</x-dc>')]
helmet=body[body.index('<helmet>')+8:body.index('</helmet>')]
markup=body[body.index('</helmet>')+9:]
script=src[src.index('data-props=')]; script=src[src.index('>',src.index('data-dc-script'))+1:src.rindex('</script>')]
runtime=open('runtime.js',encoding='utf-8').read()
html=f'''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Prajzské kilo – Závod na hranicích dějin</title>
<meta name="description" content="Noční ultratrail 100 km a tratě 50 a 30 km po hranici z roku 1742. Ludgeřovice, 10.–11. září 2027 – přesně 285 let poté.">
<meta property="og:title" content="Prajzské kilo – Závod na hranicích dějin">
<meta property="og:description" content="Noční ultratrail po hranici z roku 1742. Vyber si stranu: za pruského krále, nebo za Marii Terezii.">
<meta property="og:image" content="https://prajzskekilo.bkludgerovice.cz/img/sdileni.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Hraniční sloup mezi Fridrichem II. a Marií Terezií – Prajzské kilo 2027">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="https://prajzskekilo.bkludgerovice.cz/">
<link rel="icon" href="img/logo.png">
{helmet}
<style>@media (max-width:700px){{.wrap{{padding:0 18px}} h1{{font-size:50px!important;line-height:1.05!important}} h2{{font-size:36px!important}} header nav a:not([href^=http]){{display:none}}}}</style>
</head>
<body>
<template id="tpl">{markup}</template>
<div id="app"></div>
<script>
{runtime}
{script}
DC.mount(Component, document.getElementById('tpl'), document.getElementById('app'));
</script>
</body>
</html>
'''
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT+'/img')
open(OUT+'/index.html','w',encoding='utf-8').write(html)
for f in used: shutil.copy('../assets/'+f, OUT+'/img/'+f)
shutil.copy('../assets/sdileni.jpg', OUT+'/img/sdileni.jpg')
open(OUT+'/.htaccess','w').write("""# Přesměrování z http na https (web běží na Wedosu, certifikát zřídila M. Zapletalová)
RewriteEngine On
RewriteCond %{HTTPS} !=on
RewriteCond %{HTTP:X-Forwarded-Proto} !=https
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
""")
open(OUT+'/CNAME','w').write('prajzskekilo.bkludgerovice.cz\n')
open(OUT+'/.nojekyll','w').write('')
print('ok',len(html),sorted(used))
