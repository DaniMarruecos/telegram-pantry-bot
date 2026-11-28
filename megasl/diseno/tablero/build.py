import json, os, sys
from PIL import Image
M='oficina/moodboard'; OUT='tablero/img'
sel = {
 'web': [('A','union-boulangerie'),('A','lajoya'),('B','labour-and-wait'),('A','nakagawa'),('A','delta'),('A','santacole'),
         ('A','kingriver'),('A','santal'),('A','edisonfang'),('B','huguet'),('B','casa-bosques'),('B','cumella'),
         ('B','higashiya'),('B','choosing-keeping'),('B','printed-matter'),('A','marvell')],
 'momento': [('C','prototipo-despiece-mega'),('C','topshelf-encimera-L'),('C','configuratumadera'),('C','prototipo-tablero-3d')],
 'letra': [('D','tipo-03-cartel-precio'),('D','tipo-04-albaran'),('D','tipo-05-ferreteria'),('D','tipo-08-gubia'),('D','tipo-12-lapiz'),('D','tipo-mtm-madriles')],
 'material': [('D','color-compacto-mega'),('D','foto-tratamientos-mega')],
}
refs={d:{r['slug']:r for r in json.load(open(f'{M}/{d}/refs.json'))} for d in 'ABCD'}
def paths(r):
    c=r.get('capturas') or r.get('rutas') or []
    ps = list(c.values()) if isinstance(c,dict) else list(c)
    ps=[p for p in ps if isinstance(p,str) and p.endswith('.png') and os.path.exists(p)]
    return ps
def pick(ps,key,exclude=()):
    for p in ps:
        b=os.path.basename(p)
        if key in b and not any(e in b for e in exclude): return p
    return None
def conv(src,dst,w,maxh):
    im=Image.open(src).convert('RGB')
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    if im.height>maxh: im=im.crop((0,0,im.width,maxh))
    im.save(dst,'JPEG',quality=78,optimize=True,progressive=True)
items=[]
for grupo,lst in sel.items():
    for d,slug in lst:
        r=refs[d].get(slug)
        if not r: print('FALTA',d,slug,file=sys.stderr); continue
        ps=paths(r)
        desk=pick(ps,'1440',('larga',)) or (ps[0] if ps else None)
        mob=pick(ps,'390')
        if not desk: print('SIN IMG',slug,file=sys.stderr); continue
        conv(desk,f'{OUT}/{slug}-d.jpg',1200,900)
        im={'d':f'img/{slug}-d.jpg'}
        if mob and grupo in('web','momento'):
            conv(mob,f'{OUT}/{slug}-m.jpg',390,844); im['m']=f'img/{slug}-m.jpg'
        def j(x):
            if isinstance(x,list): return ' · '.join(map(str,x))
            if isinstance(x,str) and x.startswith('['):
                try: return ' · '.join(json.loads(x))
                except Exception: return x
            return x or ''
        items.append({'id':slug,'grupo':grupo,'nombre':r.get('nombre',''),'url':r.get('url') or r.get('url_o_fuente','').split(' · ')[0],
          'donde':' · '.join(x for x in [r.get('pais',''),r.get('sector','')] if x),
          'tiene':j(r.get('que_tiene') or r.get('que_hace')),
          'mega':r.get('que_podria_tomar_MEGA') or r.get('como_seria_en_MEGA',''),
          'riesgo':r.get('riesgo',''),'img':im})
json.dump(items,open('tablero/refs.json','w'),ensure_ascii=False,indent=0)
print(len(items),'refs')
