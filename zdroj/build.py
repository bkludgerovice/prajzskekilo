import json, re, sys
sys.path.insert(0,'.')
from texts import T, STEPS, STEP_EXTRA, STEP_CAP, PIL, QUIZ, PARTS, ZAREKOU, JAK
IMG={'smlouva':'/_blob/0c5bacb9a44c4af599250c6ad4aa78c6','kazani':'/_blob/08247da6ed30d20f5ee95ce3e801f52d','hlucin':'/_blob/15ef90563e45b26e1291b56ffdab54e7'}
D={}
tpl=open('template.html').read()
keys=set(re.findall(r'\{\{t\.(\w+)\}\}',tpl))
for L in ['cs','pl','en']:
    missing=keys-set(T[L]); assert not missing,(L,missing)
    steps=[]
    for (d,pl,ti,tx,qu),(k,v) in zip(STEPS[L],STEP_EXTRA):
        s=dict(date=d,place=pl,title=ti,text=tx,quote=qu)
        if k=='big': s['big']=v
        else: s['img']=IMG[v]; s['cap']=STEP_CAP[L][v]
        steps.append(s)
    pil=[dict(num=a,place=b,who=c,side=d,date=e,title=f,text=g) for a,b,c,d,e,f,g in PIL[L]]
    D[L]=dict(t=T[L],steps=steps,pillars=pil,quiz=QUIZ[L],parts=PARTS[L],jak=[dict(num=a,title=b,text=c,more=d,href=e) for a,b,c,d,e in JAK[L]],zarekou=[dict(year=a,title=b,text=c,src=d) for a,b,c,d in ZAREKOU[L]])
js=json.dumps(D,ensure_ascii=False).replace('</','<\\/')
out=tpl.replace('var I18N = __I18N__;\n','').replace('    var D = I18N[lang], t = D.t;','    var D = this.i18n()[lang], t = D.t;')
out=out.replace('class Component extends DCLogic {\n','class Component extends DCLogic {\n  i18n() { if (!this._i) { this._i = '+js+'; } return this._i; }\n',1)
out=out.replace('__H__',sys.argv[1])
out=out.replace('__MAPSVG__',open('../mapa/map.svg').read())
open('../project/Main.dc.html','w').write(out)
print(len(out), sorted(keys-set(T['cs'])))
