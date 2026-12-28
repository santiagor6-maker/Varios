"""Merge the validated lists, check them and the plan, and write events.json, plan.json and the workbook."""
import json, sys, re, datetime as D
from urllib.parse import urlparse
import plan as P
from extra import EXTRA, enrich
SRC = sys.argv[1]
DROP = {"1-02","2-x01","4-02","7-x04","2-58","7-34"}  # duplicates of 4-x01, 5-x01, 4-x02, 6-x09, 1-61; 1-02 already done
NEAR = re.compile(r"plenitude|la défense|nanterre|chatou|colombes|longchamp|acclimatation|louis vuitton|saint-germain-en-laye|courbevoie", re.I)
KEYS = "title category start end date_flex dates_note time venue area price free booking why priority level book_url june".split()
evs, err = [], []
for n in range(1,8):
    for e in json.load(open(f"{SRC}/out{n}.json"))["events"]:
        if e["uid"] in DROP: continue
        r = {"id": e["uid"], **{k: e.get(k) for k in KEYS}}
        r["end"] = r["end"] or r["start"]
        a, b = D.date.fromisoformat(r["start"]), D.date.fromisoformat(r["end"])
        if b < a: err.append((e["uid"],"end<start"))
        if a.year > 2027 or b < D.date(2027,2,12): err.append((e["uid"],"out of range",r["start"],r["end"]))
        r["near"] = bool(NEAR.search(f"{r['venue']} {r['area']}")) and n != 7
        r["june"] = bool(r["june"]) or a >= D.date(2027,6,1)
        src=[]
        for s in [dict(url=(e.get("evidence") or {}).get("url"))] + (e.get("sources") or []):
            u = s.get("url")
            if u and u.startswith("https://") and u not in src: src.append(u)
        r["src"] = src[:3]
        if not src: err.append((e["uid"],"no source"))
        if r["level"] == "D" and "estimad" not in (r["dates_note"] or "").lower(): err.append((e["uid"],"D without note"))
        evs.append({k:v for k,v in r.items() if v not in (None,"",False)})
for x in EXTRA:
    x["near"]=bool(NEAR.search(f"{x.get('venue')} {x.get('area')}")); evs.append({k:v for k,v in x.items() if v not in (None,"",False)})
evs=[enrich(e) for e in evs]
ids = {e["id"]: e for e in evs}
def chk(where, us, day=None):
    for u in us:
        if u not in ids: err.append((where,"unknown",u)); continue
        if day and not ids[u].get("date_flex"):
            e=ids[u]
            if not e["start"] <= day <= e["end"] and ids[u]["category"]!="practico": err.append((where,"date mismatch",u,day,e["start"],e["end"]))
prev=None
for w in P.W:
    if D.date.fromisoformat(w["start"]).weekday() > 5: err.append((w["id"],"bad start"))
    for v in (w.get("variants") or {"":w}).values():
        for d,m,t,us,*_ in v["slots"]:
            chk(w["id"]+" "+m,us,d)
            day="lunes martes miércoles jueves viernes sábado domingo".split()[D.date.fromisoformat(d).weekday()]
            if re.match("lunes|martes|miércoles|jueves|viernes|sábado|domingo",m.lower()) and not (day in m.lower()): err.append((w["id"],m,d,day))
    chk(w["id"]+" week",[u for _,u in w["week"]]); chk(w["id"]+" alt",[w["rain"][1],w["free"],w["study"][1]])
    for k in (w["rain"][1],w["free"],w["study"][1]):
        e=ids.get(k)
        if e and (e["end"]<w["start"] or e["start"]>w["end"]): err.append((w["id"],"alt outside weekend",k,e["start"],e["end"]))
    if ids.get(w["free"]) and not ids[w["free"]].get("free"): err.append((w["id"],"free pick not flagged free",w["free"],ids[w["free"]].get("price")))
for b in P.BOOK: chk("book "+b[1],b[3])
for b in P.WISH: chk("wish "+b[0],b[2])
chk("pract",P.PRACT)
seen={}
for e in evs:
    k=(re.sub(r"\W+","",e["title"].lower())[:22],e["start"])
    if k in seen: err.append(("dup",seen[k],e["id"],e["title"]))
    seen[k]=e["id"]
print(len(evs),{l:sum(e["level"]==l for e in evs) for l in "ABCD"}); print(*err,sep="\n")
evs.sort(key=lambda e:(e["start"],e["end"],e["title"]))
with open("events.json","w") as f: f.write("[\n"+",\n".join(json.dumps(e,ensure_ascii=False) for e in evs)+"\n]\n")
# weekday rows: find the day each one happens and sort them by date
ALTR=re.compile(r"^(O bien|Opcional|Si |Extra|Domingo en París|Día por fijar$)")
KEEP={"1-30","1-41"}  # undated matches that are the main plan
for w in P.W:
    for v in (w.get("variants") or {"":w}).values():
        s=[(*x[:4],bool(ALTR.search(x[1])) and not KEEP&set(x[3])) for x in v["slots"]]
        v["slots"]=s
MON="ene feb mar abr may jun jul ago sep oct nov dic".split()
def when(w,t,u):
    e=ids[u]; a=D.date.fromisoformat(w["start"]); m=re.search(r"(?:lunes|martes|miércoles|jueves|viernes|sábado|domingo) (\d{1,2})\b",t)
    day=lambda d: next(x for x in (a+D.timedelta(n) for n in range(28)) if x.day==int(d))
    two=re.search(r"(?<!, )\b(\d{1,2}) o (?:el |jueves )?(\d{1,2})",t)
    if two: return day(two[1]),day(two[2])
    if m and not re.search(r"\b(?:hasta|desde)\b[^:;]*"+re.escape(m[0]),t): return day(m[1]),day(m[1])
    s,f=D.date.fromisoformat(e["start"]),D.date.fromisoformat(e["end"])
    return s,f
for w in P.W:
    w["week"].sort(key=lambda x:(lambda s,f:(1,f) if (f-s).days>21 else (0,max(s,D.date.fromisoformat(w["end"]))))(*when(w,*x)))
json.dump([dict(cost=P.COST,mid=P.MID,extra=P.EXTRA,w=P.W,snow=P.SNOW,tip=P.SNOWTIP,note=P.SNOWNOTE,june=P.JUNE,book=P.BOOK,wish=P.WISH,pract=P.PRACT)],open("plan.json","w"),ensure_ascii=False,indent=1)

# --- workbook, same layout as the previous agenda, expanded ---
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
DAY="Lun Mar Mié Jue Vie Sáb Dom".split(); LV=dict(A="Organizador",B="Otra web fiable",C="Solo terceros",D="Fecha estimada")
CAT=dict(deporte="Deporte",expo="Exposición",festival="Festival",salon="Salón",musica="Música",escena="Teatro y danza",gastronomia="Gastronomía",juegos="Juegos",paseo="Paseo",escapada="Escapada",practico="Práctico")
BLUE,LINK="0A3AA0","0A3AA0"; dt=D.date.fromisoformat; thin=Side(style="thin",color="D4DBEA")
wb=Workbook(); wb.remove(wb.active)
def link(e): return e.get("book_url") or e["src"][0]
def sheet(name,head,widths,filt=True):
    ws=wb.create_sheet(name); ws.append(head)
    for c in ws[1]: c.font=Font(bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor=BLUE); c.alignment=Alignment(vertical="center",wrap_text=True)
    ws.row_dimensions[1].height=30
    for i,w in enumerate(widths): ws.column_dimensions[ws.cell(1,i+1).column_letter].width=w
    ws.freeze_panes="A2"; ws.page_setup.orientation="landscape"; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.print_title_rows="1:1"
    return ws
def add(ws,vals,fill=None,bold=False,h=None):
    ws.append([v[0] if isinstance(v,tuple) else v for v in vals]); r=ws.max_row; lines=1
    for i,v in enumerate(vals):
        c=ws.cell(r,i+1); c.alignment=Alignment(vertical="top",horizontal="left",wrap_text=True,indent=1 if i else 0); c.border=Border(bottom=thin,right=thin); c.font=Font(bold=bold)
        if fill: c.fill=PatternFill("solid",fgColor=fill)
        if isinstance(v,tuple): c.hyperlink=v[1]; c.font=Font(color=LINK,underline="single")
        if isinstance(c.value,D.date): c.number_format="dd/mm/yyyy"; c.alignment=Alignment(vertical="top",horizontal="left")
        w=ws.column_dimensions[c.column_letter].width
        if isinstance(c.value,str): lines=max(lines,sum(-(-len(p)//(w*1.0)) or 1 for p in c.value.split('\n'))) if ws.title!='Calendario Semana' or i<7 else lines
    ws.row_dimensions[r].height=h or 14.5*int(lines)+4
def short(t):
    if len(t)>38: t=re.sub(r" \([^)]*\)","",t)
    p=t.split(": ")
    if len(t)>38 and len(p)>1: t=p[1] if p[0] in ("Ballet","Ópera","Seis Naciones","Danza","Musical","Ópera cómica") else p[0]
    return t if len(t)<=38 else t[:36].rsplit(" ",1)[0]+"…"
def evs3(us,n=4): return [(short(ids[u]["title"])+(" (agotado)" if ids[u].get("sale") else ""),link(ids[u])) for u in us[:n]]+[""]*(n-len(us[:n]))
def price(us):
    p=[(short(ids[u]["title"]),ids[u].get("price") or "Gratis") for u in us[:3] if ids[u].get("price") or ids[u].get("free")]
    if len(us)>1: return "\n".join(f"{a}: {b}" for a,b in p)
    return " / ".join(dict.fromkeys(ids[u].get("price") or ("Gratis" if ids[u].get("free") else "") for u in us[:3] if ids[u].get("price") or ids[u].get("free"))).strip(" /")
ws=sheet("Calendario Semana",["Fecha","Día","Momento","PLAN","REAL","Precio","Desde La Défense (aprox.)","Evento 1","Evento 2","Evento 3","Evento 4"],[17,7,24,56,20,42,32,40,40,40,40])
def head(t,color=BLUE):
    ws.append([t]); r=ws.max_row; ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=7)
    c=ws.cell(r,1); c.font=Font(bold=True,size=13 if color==BLUE else 11,color="FFFFFF"); c.fill=PatternFill("solid",fgColor=color); c.alignment=Alignment(vertical="center",wrap_text=True); ws.row_dimensions[r].height=(24 if color==BLUE else 19)*(1+(len(t)>(140 if color==BLUE else 170)))
def BUD(w): return ("Solo entradas, para dos: " if w['budget'].startswith('desde') else "Total estimado para dos: ")+w['budget'] if "budget" in w else "gasto según la semana de nieve"
def ways(us):  # name the event when a slot offers more than one
    us=[u for u in us if ids[u]["category"]!="practico"]
    w=[(short(ids[u]["title"]),ids[u]["way"]) for u in us if ids[u].get("way")]
    return w[0][1] if len(us)==1 and w else w[0][1] if w and len(w)==len(us) and len({x for _,x in w})==1 else "\n".join(f"{a}: {b}" for a,b in w)
def line(d,m,t,us,fill): 
    add(ws,[dt(d) if d else "",DAY[dt(d).weekday()] if d else "",m,t,"",price(us),ways(us),*evs3(us)],fill)
for n,w in enumerate(P.W):
    head(f'{w["label"]} · {w.get("title") or w["name"]} · {BUD(w)}')
    if w.get("notice"): line(None,"Aviso",w["notice"],[],"FFF4D6")
    vs=w.get("variants"); base="FFFFFF"
    for key,v in (vs or {"":w}).items():
        f={"a":"E3F1FB","b":"FFF4D6","":base}[key]
        if vs: head({"a":"Si la nieve es del 14 al 21 de febrero: ","b":"Si la nieve es del 21 al 28 de febrero: "}[key]+v["title"]+" · "+v["budget"],"5B7FC7" if key=="a" else "8A6A10")
        if vs and v.get("notice"): line(None,"Aviso",v["notice"],[],"FFF4D6")
        for d,m,t,us,alt in v["slots"]:
            line(d,("Alternativa · " if alt else "")+m,t,us,f)
            if alt:
                for c in ws[ws.max_row][:7]: c.font=Font(italic=True,color="55607A")
    g="F4F6FA"
    away=" (solo si estás en París)" if vs else ""
    line(None,"Si llueve"+away,w["rain"][0],[w["rain"][1]],g)
    line(None,"Gratis"+away,w.get("freetext") or ids[w["free"]].get("why",""),[w["free"]],g)
    line(None,"Si toca estudiar (visita corta)"+away,w["study"][0]+".",[w["study"][1]],g)
    for t,u in w["week"]:
        a,z=when(w,t,u); line(a.isoformat() if a==z else None,w.get("weekname","Entre semana, después")+away,t+".",[u],g)
        if a!=z: ws.cell(ws.max_row,1).value=f"{a.day} o {z.day} {MON[z.month-1]}" if re.search(r"(?<!, )\b\d{1,2} o (?:el |jueves )?\d",t) else (f"{a.day} {MON[a.month-1]} a " if a>=D.date.fromisoformat(w["start"]) else "hasta ")+f"{z.day} {MON[z.month-1]}"
def cost(w,k):
    v=[]
    for t in (P.COST,P.MID,P.EXTRA):
        c=t.get(w["id"],0); v.append((v[-1] if v else 0)+(c[k] if isinstance(c,dict) else c))
    return v
cal=ws; ws=sheet("Presupuesto",["Fin de semana","Plan","Mínimo, para dos","Precio medio (recomendado)","Precio medio y extras","Gasto real","Qué cubre"],[18,48,18,18,20,16,80])
snow3=lambda x:(lambda t:[t[0],sum(t)//2,t[1]])(eur(x["total"]))
eur=lambda t:[int(x.replace(".","")) for x in re.findall(r"[\d.]+",t)]
for w in P.W:
    v=(w.get("variants") or {}).get("b",w); add(ws,[w["label"],v["title"],*cost(w,"b"),None,v.get("budget") or w.get("budget","")])
n=ws.max_row
add(ws,["Total","16 fines de semana, con la nieve del 21 al 28",*[f"=SUM({c}2:{c}{n})" for c in "CDEF"],"El mínimo usa la entrada más barata de cada plan. El precio medio usa el punto medio de los precios publicados: es la cifra que conviene reservar. La última suma los extras: barbacoa a precio de enero, PSG–Estrasburgo, Star Wars, U2 y el ballet de mayo. Al PSG–Lens le sumo 60 € de margen, estimación mía. Del 5 al 7 de marzo, del 23 al 25 de abril y del 28 al 31 de mayo solo hay precios «desde» o de referencia: el medio es igual al mínimo y puede subir. Holanda y el Loira incluyen tren, hotel y comidas. Faltan el derbi, el Café Festival, las apuestas, el transporte y las comidas del resto."],"E3EAFB",True)
add(ws,["Nieve aparte","Les Sept Laux, 7 noches",*snow3(P.SNOW[0]),None,"De la opción barata a la cara, con el punto medio en el centro. Viaje, forfaits y estudio para dos; sin material ni comidas. Con el estudio a 1.608 €, unos 2.250–2.450 €."],"FFF4D6")
d=[sum(cost(w,"a")[k]-cost(w,"b")[k] for w in P.W) for k in (0,1,2)]
add(ws,["Si eliges Andorra","Diferencia frente a Les Sept Laux",*d,None,"La nieve del 14 al 21 cambia el plan de febrero y adelanta Billie Holiday, que ya no pagas en mayo."],"E3F1FB")
add(ws,["Total","16 fines de semana, con Andorra",*[f"={c}{n+1}+{c}{n+3}" for c in "CDE"],None,"Se recalcula si cambias los importes de marzo a mayo."],"E3F1FB",True)
add(ws,["Nieve aparte","Andorra, 7 noches",*snow3(P.SNOW[2]),None,"De la opción barata a la cara, con el punto medio en el centro. Viaje, forfaits y estudio para dos; sin material ni comidas."],"E3F1FB")
for row in ws.iter_rows(min_row=2,min_col=3,max_col=6):
    for c in row: c.number_format='#,##0" €"'
ws=sheet("Resumen",["Fechas","Plan","Mínimo, para dos","Precio medio","Qué reservar y cuándo"],[26,56,16,16,82])
for w in P.W:
    for key,v in (w.get("variants") or {"":w}).items():
        c=cost(w,key or "b"); b=P.BUY[w["id"]]
        add(ws,[w["label"]+{"a":", nieve del 14 al 21","b":", nieve del 21 al 28","":""}[key],v["title"],c[0],c[1],b[key] if key else b],{"a":"E3F1FB","b":"FFF4D6","":None}[key])
for row in ws.iter_rows(min_row=2,min_col=3,max_col=4):
    for c in row: c.number_format='#,##0" €"'
ws.page_setup.fitToHeight=1; wb.move_sheet(ws,-(len(wb.sheetnames)-1)); wb.active=0
ws=sheet("Nieve",["Destino","Semana","Total para dos","Transporte","Forfaits","Alojamiento","Cómo se llega","Días de clase","Te pierdes","Enlace"],[18,20,18,16,24,22,36,32,36,32])
for x in P.SNOW: add(ws,[x["name"],x["week"],x["total"]+(f'; {x["seen"]}' if x.get("seen") else ""),x["trip"],x["pas"],x["bed"],x["way"],x["clases"],x["miss"],evs3([x["uid"]],1)[0]])
for t in [P.SNOWTIP]+P.SNOWNOTE.split("\n"):
    ws.append([t]); ws.merge_cells(start_row=ws.max_row,start_column=1,end_row=ws.max_row,end_column=9); c=ws.cell(ws.max_row,1); c.alignment=Alignment(wrap_text=True,vertical="top"); ws.row_dimensions[ws.max_row].height=15*(-(-len(t)//180))+5
H=["Desde","Hasta","Evento","Descripción","Hora","Lugar","Zona","Precio","Fuente de la fecha","Tipo","Deporte","Entradas","Imprescindible","Nota sobre fechas","Desde La Défense (aprox.)","Enlace","Fuente"]; Wd=[12,12,36,42,18,27,20,27,14,14,13,34,14,40,26,38,38]
def evrow(e): return [dt(e["start"]),dt(e["end"]),e["title"],e.get("why",""),e.get("time",""),e.get("venue",""),e.get("area",""),e.get("price") or ("Gratis" if e.get("free") else "No encontrado: mira la taquilla" if e["category"]!="practico" else ""),LV[e["level"]],CAT[e["category"]],e.get("sport",""),e.get("booking",""),"Sí" if e.get("priority")==1 else "",e.get("dates_note",""),e.get("way",""),(link(e),link(e)),(e["src"][0],e["src"][0])]
def dump(name,rows):
    ws=sheet(name,H,Wd)
    for e in rows:
        v=evrow(e); add(ws,v,h=14.5*max(-(-len(str(x))//(Wd[i]*1.02)) for i,x in enumerate(v[:13]) if x)+5)
    ws.auto_filter.ref=ws.dimensions; ws.freeze_panes="D2"
span=lambda e:(dt(e["end"])-dt(e["start"])).days
main=[e for e in evs if not e.get("june") and e["category"]!="practico"]
dump("Actividades",sorted((e for e in main if span(e)<=21),key=lambda e:(max(e["start"],"2027-02-13"),e["end"])))
dump("Exposiciones y temporadas",sorted((e for e in main if span(e)>21),key=lambda e:e["end"]))
ws=sheet("Reservas",["Cuándo","Bloque","Evento","Fecha","Precio","Consejo","Hecho","Enlace"],[26,30,44,22,44,56,10,42])
for n,(a,b_,c,us) in enumerate(P.BOOK):
    for k,u in enumerate(us):
        e=ids[u]; f=lambda x:dt(x).strftime("%d/%m/%Y")
        add(ws,[a,b_,e["title"]+(" (sin entradas el 23 dic)" if e.get("sale") else ""),f(e["start"]) if e["start"]==e["end"] else f(e["start"])+" a "+f(e["end"]),e.get("price",""),c if k==0 else e.get("booking",""),"",(link(e),link(e))],"F4F6FA" if n%2 else None)
ws.auto_filter.ref=ws.dimensions
from openpyxl.worksheet.datavalidation import DataValidation
dv=DataValidation(type="list",formula1='"Sí,No,No hace falta"',allow_blank=True); ws.add_data_validation(dv); dv.add(f"G2:G{ws.max_row}")
ws=sheet("Lista pendiente",["Actividad","Propuesta","REAL","Enlace 1","Enlace 2","Enlace 3"],[28,60,22,36,36,36])
for a,b_,us,l,w in P.WISH: add(ws,[a,b_,""]+([(l[0],l[1])]+[""]*2 if l and not us else evs3(us,3)))
for a,b_,us in P.JUNE: add(ws,["Junio: "+a,b_,""]+evs3(us,3))
dump("Junio",[e for e in evs if e.get("june")]); dump("Práctico",[ids[u] for u in P.PRACT]+[e for e in evs if e["category"]=="practico" and not e.get("june") and e["id"] not in P.PRACT])
from openpyxl.worksheet.page import PageMargins
for ws in wb:  # print only the columns that matter on paper: A4 landscape
    last={"Calendario Semana":"G","Reservas":"G","Lista pendiente":"C","Nieve":"I","Presupuesto":"G","Resumen":"E"}.get(ws.title,"I")
    ws.print_area=f"A1:{last}{ws.max_row}"; ws.page_setup.paperSize=9; ws.page_margins=PageMargins(.3,.3,.4,.4,.2,.2); ws.oddFooter.center.text="&A · &P de &N"
wb["Calendario Semana"].column_dimensions["D"].width=60
_rows=[tuple(c.value for c in r) for r in wb["Calendario Semana"].iter_rows()]
assert not any(a==b for a,b in zip(_rows,_rows[1:])),"duplicate consecutive calendar rows"
wb.save("agenda-paris-2027.xlsx")
# openpyxl leaves formulas without a stored result; previews that do not recalculate would show empty totals.
import shutil,zipfile
ws=wb["Presupuesto"]
def val(c):
    v=ws[c].value
    if not isinstance(v,str): return v or 0
    if m:=re.fullmatch(r"=SUM\((\w)(\d+):\w(\d+)\)",v): return sum(val(f"{m[1]}{r}") for r in range(int(m[2]),int(m[3])+1))
    return sum(val(x) for x in v[1:].split("+"))
X="agenda-paris-2027.xlsx"; part=f"xl/worksheets/sheet{wb.sheetnames.index(ws.title)+1}.xml"
with zipfile.ZipFile(X) as a, zipfile.ZipFile(X+".tmp","w",zipfile.ZIP_DEFLATED) as b:
    for i in a.infolist():
        d=a.read(i)
        if i.filename==part:
            d,k=re.subn(r'(<c r="(\w+)"[^>]*><f>[^<]*</f>)<v ?/>|(<c r="(\w+)"[^>]*><f>[^<]*</f>)<v></v>',lambda m:f"{m[1] or m[3]}<v>{val(m[2] or m[4])}</v>",d.decode()); assert k,"no formula cells patched"; d=d.encode()
        b.writestr(i,d)
shutil.move(X+".tmp",X)
