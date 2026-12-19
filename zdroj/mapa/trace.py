import numpy as np, json
from PIL import Image
from scipy import ndimage
from skimage.graph import route_through_array
m=np.asarray(Image.open('/tmp/mapa/mask.png'))>0
# remove specks: keep components > 15 px
lab,n=ndimage.label(ndimage.binary_dilation(m,iterations=2))
sizes=ndimage.sum(m,lab,range(1,n+1))
keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>=12])
md=ndimage.binary_dilation(m&keep,iterations=3)
cost=np.where(md,1.0,25.0)
P=[(1340,958),(1300,998),(1253,1030),(1187,1017),(1167,1027),(1112,971),(1030,906),(976,877),(944,832),(857,838),(826,838),(780,830),(768,821),(733,791),(663,783),(605,767),(545,777),(449,750),(450,709),(494,645),(644,589),(805,481),(820,378),(837,375),(851,296),(907,349),(929,367),(886,457),(933,531),(978,580),(926,629),(925,713),(1004,716),(1209,776),(1266,789),(1269,742),(1312,754),(1382,761),(1409,800),(1428,872),(1443,876),(1516,847),(1525,878),(1539,906),(1483,997),(1439,1025),(1400,1033),(1382,1026),(1340,958)]
ys,xs=np.nonzero(m&keep)
def snap(x,y):
    y+=26
    d=(xs-x)**2+(ys-y)**2; i=d.argmin()
    return (ys[i],xs[i]) if d[i]<45**2 else (y,x)
S=[snap(*p) for p in P]
path=[]
for a,b in zip(S,S[1:]):
    p,_=route_through_array(cost,a,b,fully_connected=True,geometric=True)
    path+=p if not path else p[1:]
path=np.array(path)[:,::-1]  # x,y
# simplify: every 6th
pts=path[::6].tolist()+[path[-1].tolist()]
L=sum(np.hypot(*(np.diff(path,axis=0).T)))
json.dump({'pts':pts,'pins':[[int(x),int(y)] for y,x in S]},open('/home/user/web/mapa/route_px.json','w'))
print(len(path),len(pts),'len px',L)
