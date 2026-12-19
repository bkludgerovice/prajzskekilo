import json, math
import numpy as np
d=json.load(open('/home/user/web/mapa/route_px.json'))
OX,OY=230,250; W,H=1480,880
def T(p): return (p[0]-OX, p[1]-OY)
pts=np.array([T(p) for p in d['pts']],float)
# smooth (closed loop)
k=4
sm=np.array([pts[max(0,i-k):i+k+1].mean(0) for i in range(len(pts))])
sm=sm[::2]
def catmull(P,closed=False):
    s=f'M{P[0][0]:.1f},{P[0][1]:.1f}'
    n=len(P)
    for i in range(n-1):
        p0=P[i-1] if i>0 else P[i]; p1=P[i]; p2=P[i+1]; p3=P[i+2] if i+2<n else P[i+1]
        c1=p1+(p2-p0)/6; c2=p2-(p3-p1)/6
        s+=f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return s
route=catmull(sm)
def P(lst): return np.array([T(p) for p in lst],float)
opava=P([(150,742),(240,752),(330,768),(420,772),(500,786),(580,796),(650,806),(720,832),(790,858),(860,872),(930,874),(980,886),(1030,920),(1080,960),(1120,1000),(1160,1035),(1230,1060),(1320,1078),(1400,1082),(1445,1068)])
odra=P([(1330,1135),(1380,1100),(1445,1068),(1500,1010),(1545,955),(1575,880),(1590,790),(1575,700),(1530,610),(1480,520),(1440,440),(1400,350),(1350,260)])
olza=P([(1584,742),(1640,770),(1700,790),(1760,830)])
border=np.vstack([opava[:-1],odra[2:8]])  # Opava up to confluence, then Odra north to Olza mouth
places=[ # x,y (big px), name, german, size, anchor
(1395,955,'Ludgeřovice','Ludgerstal',30,'start'),
(1215,935,'Hlučín','Hultschin',26,'middle'),
(1120,1090,'Děhylov','',18,'middle'),
(1100,850,'Kozmice','',18,'middle'),
(920,790,'Dolní Benešov','Beneschau',20,'middle'),
(745,740,'Kravaře','Krawarn',24,'middle'),
(690,880,'Štítina','',17,'middle'),
(330,730,'Opava','Troppau',28,'middle'),
(650,680,'Štěpánkovice','',17,'middle'),
(735,545,'Kobeřice','',17,'end'),
(790,330,'Sudice','',17,'end'),
(1000,400,'Krzanowice','Kranowitz',20,'start'),
(1010,560,'Chuchelná','',17,'start'),
(855,712,'Bolatice','',17,'end'),
(1040,760,'Bohuslavice','',17,'start'),
(1320,720,'Darkovice','',17,'middle'),
(1460,830,'Šilheřovice','Schillersdorf',18,'start'),
(1600,975,'Bohumín','Oderberg',24,'start'),
]
posts=[ # x,y big px, numeral, side color
(1175,1040,'LII','#1a1a1a'),(1128,1008,'LIII · XLIX','#1a1a1a'),(1072,955,'LIV','#1a1a1a'),(1005,900,'LV','#1a1a1a'),(940,872,'LVI','#1a1a1a'),(810,858,'LVII','#1a1a1a'),(640,805,'LVIII','#1a1a1a')]
ink='#3b2a18'; red='#9d241c'
o=[]
o.append(f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Mapa trasy Prajzského kila" style="display:block;width:100%;height:auto">')
o.append('<defs><filter id="mrough"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter>'
 '<radialGradient id="mvig" cx="50%" cy="50%" r="70%"><stop offset="60%" stop-color="#7a5a2a" stop-opacity="0"/><stop offset="100%" stop-color="#5a3d1a" stop-opacity=".35"/></radialGradient></defs>')
o.append(f'<rect width="{W}" height="{H}" fill="#ecdcb4"/>')
o.append(f'<filter id="mpap"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="2"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .32  0 0 0 0 .15  0 0 0 .22 0"/></filter><rect width="{W}" height="{H}" filter="url(#mpap)"/>')
o.append(f'<rect width="{W}" height="{H}" fill="url(#mvig)"/>')
# hachured hills hint (sparse strokes) – deterministic
rng=np.random.default_rng(3)
hills=[(560,1040,120),(700,1000,90),(880,1080,110),(1000,640,70),(960,520,50),(1250,860,60)]
for hx,hy,r in hills:
    hx-=OX; hy-=OY
    for i in range(int(r/3)):
        a=rng.uniform(0,2*math.pi); rr=rng.uniform(0.2,1)*r
        x=hx+math.cos(a)*rr; y=hy+math.sin(a)*rr*0.6
        o.append(f'<path d="M{x:.0f},{y:.0f} l{rng.uniform(-3,3):.1f},9" stroke="{ink}" stroke-width="1.2" opacity=".35"/>')
g='<g filter="url(#mrough)" fill="none" stroke-linecap="round" stroke-linejoin="round">'
o.append(g)
for riv,w in [(opava,9),(odra,13),(P([(1584,742),(1640,770),(1700,790),(1760,830)]),6)]:
    dd=catmull(riv)
    o.append(f'<path d="{dd}" stroke="#7d93a0" stroke-width="{w+4}" opacity=".55"/>')
    o.append(f'<path d="{dd}" stroke="#b9c7c4" stroke-width="{w}"/>')
# 1742 border: alternating black/red dashes along rivers
bd=catmull(border)
o.append(f'<path d="{bd}" stroke="#1a1a1a" stroke-width="5" stroke-dasharray="16 16"/>')
o.append(f'<path d="{bd}" stroke="{red}" stroke-width="5" stroke-dasharray="16 16" stroke-dashoffset="16"/>')
# route
o.append(f'<path d="{route}" stroke="#f6ead0" stroke-width="13" opacity=".9"/>')
o.append(f'<path d="{route}" stroke="{red}" stroke-width="7" stroke-dasharray="2 11"/>')
o.append('</g>')
# river labels
o.append(f'<text x="{560-OX}" y="{835-OY}" font-family="EB Garamond,serif" font-style="italic" font-size="22" fill="#4e6670" transform="rotate(6 {560-OX} {835-OY})">Oppa fl.</text>')
o.append(f'<text x="{1545-OX}" y="{560-OY}" font-family="EB Garamond,serif" font-style="italic" font-size="24" fill="#4e6670" transform="rotate(62 {1545-OX} {560-OY})">Oder fl.</text>')
# places
for x,y,n,de,s,an in places:
    x-=OX;y-=OY
    o.append(f'<circle cx="{x}" cy="{y+12}" r="4" fill="{ink}"/>' if n!='Ludgeřovice' else '')
    o.append(f'<text x="{x}" y="{y}" text-anchor="{an}" font-family="EB Garamond,serif" font-weight="600" font-size="{s}" fill="{ink}" stroke="#ecdcb4" stroke-width="4" paint-order="stroke">{n}</text>')
    if de: o.append(f'<text x="{x}" y="{y-s+2}" text-anchor="{an}" font-family="Grenze Gotisch,serif" font-size="{int(s*0.7)}" fill="#6b4f2a" stroke="#ecdcb4" stroke-width="3" paint-order="stroke">{de}</text>')
# posts
for x,y,num,c in posts:
    x-=OX;y-=OY
    o.append(f'<g transform="translate({x},{y})"><rect x="-4" y="-22" width="8" height="24" fill="#5a3b1e" stroke="#2a1a0c" stroke-width="1.5"/><rect x="-7" y="-26" width="14" height="7" fill="#1a1a1a"/><rect x="-7" y="-19" width="14" height="4" fill="{red}"/></g>')
    o.append(f'<text x="{x+9}" y="{y+22}" font-family="EB Garamond,serif" font-weight="600" font-size="15" fill="#2a1a0c" stroke="#ecdcb4" stroke-width="3" paint-order="stroke">{num}</text>')
# start/finish
sx,sy=float(sm[0][0]),float(sm[0][1])
o.append(f'<g transform="translate({sx},{sy})"><circle r="17" fill="{red}" stroke="#2a1a0c" stroke-width="2"/><path d="M-6,-9 L-6,10 M-6,-9 L9,-4 L-6,1" stroke="#f6ead0" stroke-width="3" fill="none"/></g>')
o.append(f'<text x="{sx}" y="{sy-26}" text-anchor="middle" font-family="Grenze Gotisch,serif" font-size="24" fill="{red}" stroke="#ecdcb4" stroke-width="4" paint-order="stroke">Start · Cíl</text>')
# compass rose
cx,cy=110,130
o.append(f'<g transform="translate({cx},{cy})" stroke="{ink}" fill="none"><circle r="58" stroke-width="1.5"/><circle r="50" stroke-width=".8"/>'
 f'<path d="M0,-72 L12,0 L0,72 L-12,0 Z" fill="#ecdcb4" stroke-width="1.5"/><path d="M0,-72 L12,0 L-12,0 Z" fill="{ink}"/>'
 f'<path d="M-72,0 L0,10 L72,0 L0,-10 Z" fill="#ecdcb4" stroke-width="1.5"/><path d="M72,0 L0,-10 L0,10 Z" fill="{ink}" opacity=".6"/></g>')
o.append(f'<text x="{cx}" y="{cy-80}" text-anchor="middle" font-family="Grenze Gotisch,serif" font-size="26" fill="{ink}">N</text>')
# scale bar: 34.5 px/km -> 5 km = 172.5
bx,by=60,H-60
o.append(f'<g transform="translate({bx},{by})"><rect width="172.5" height="10" fill="none" stroke="{ink}" stroke-width="1.5"/>'+''.join(f'<rect x="{i*34.5}" width="34.5" height="10" fill="{ink}"/>' for i in range(0,5,2))+
 f'<text x="0" y="-8" font-family="EB Garamond,serif" font-size="16" fill="{ink}">0</text><text x="172.5" y="-8" text-anchor="middle" font-family="EB Garamond,serif" font-size="16" fill="{ink}">5 km</text></g>')
# cartouche
o.append(f'<g transform="translate({W-430},40)"><rect width="390" height="128" fill="#f3e6c4" stroke="{ink}" stroke-width="2"/><rect x="7" y="7" width="376" height="114" fill="none" stroke="{ink}" stroke-width=".8"/>'
 f'<text x="195" y="44" text-anchor="middle" font-family="Grenze Gotisch,serif" font-size="30" fill="{ink}">Prajzské kilo</text>'
 f'<text x="195" y="74" text-anchor="middle" font-family="EB Garamond,serif" font-style="italic" font-size="19" fill="{ink}">Delineatio itineris ad confinia anni MDCCXLII</text>'
 f'<text x="195" y="104" text-anchor="middle" font-family="EB Garamond,serif" font-size="17" letter-spacing="3" fill="{red}">MMXXVII · C KM</text></g>')
# frame
o.append(f'<rect x="10" y="10" width="{W-20}" height="{H-20}" fill="none" stroke="{ink}" stroke-width="3"/><rect x="18" y="18" width="{W-36}" height="{H-36}" fill="none" stroke="{ink}" stroke-width="1"/>')
o.append('</svg>')
s='\n'.join(x for x in o if x)
open('/home/user/web/mapa/map.svg','w').write(s)
print(len(s))
