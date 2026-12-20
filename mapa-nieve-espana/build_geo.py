import json, math, sys
G=sys.argv[1]
LON0,LAT0,K=-9.6,44.0,100
C=math.cos(math.radians(40))
def P(lon,lat): return ((lon-LON0)*C*K,(LAT0-lat)*K)
def dp(pts,eps):
    if len(pts)<3: return pts
    a,b=pts[0],pts[-1]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1e-9
    i,dm=0,0
    for j in range(1,len(pts)-1):
        p=pts[j]; d=abs(dy*p[0]-dx*p[1]+b[0]*a[1]-b[1]*a[0])/L if L>1e-9 else math.hypot(p[0]-a[0],p[1]-a[1])
        if d>dm: i,dm=j,d
    if dm>eps: return dp(pts[:i+1],eps)[:-1]+dp(pts[i:],eps)
    return [a,b]
def path(geom,eps=0.7,minarea=4):
    polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
    out=[]
    for poly in polys:
        for ring in poly:
            pts=[P(*c[:2]) for c in ring]
            xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
            if (max(xs)-min(xs))*(max(ys)-min(ys))<minarea: continue
            if max(xs)<-150 or min(xs)>1300 or max(ys)<-150 or min(ys)>1000: continue
            s=dp(pts,eps)
            if len(s)<4: continue
            out.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in s)+'Z')
    return ''.join(out)
names={'Castilla-Leon':'Castilla y León','Cataluña':'Cataluña','La Rioja':'La Rioja','Baleares':'Illes Balears','Cantabria':'Cantabria','Andalucia':'Andalucía','Asturias':'Asturias','Valencia':'C. Valenciana','Navarra':'Navarra','Galicia':'Galicia','Aragon':'Aragón','Madrid':'Madrid','Extremadura':'Extremadura','Castilla-La Mancha':'Castilla-La Mancha','Pais Vasco':'País Vasco','Murcia':'Murcia'}
d=json.load(open(G+'/communities.geojson'))
ccaa=[{'n':names[f['properties']['name']],'d':path(f['geometry'])} for f in d['features'] if f['properties']['name'] in names]
c=json.load(open(G+'/countries.geojson'))
nb=[]
for f in c['features']:
    a=f['properties']['ADM0_A3']
    if a in ('PRT','FRA','AND','MAR','DZA','ITA','CHE'):
        nb.append({'n':f['properties']['NAME_ES'] if 'NAME_ES' in f['properties'] else f['properties']['NAME'],'a':a,'d':path(f['geometry'],0.9,6)})
json.dump({'ccaa':ccaa,'nb':nb},open('geo.json','w'),ensure_ascii=False)
print(sum(len(x['d']) for x in ccaa+nb))
