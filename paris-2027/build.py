"""Merge the validated lists, check them and the plan, and write events.json, plan.json and the workbook."""
import json, sys, re, datetime as D
from urllib.parse import urlparse
import plan as P
SRC = sys.argv[1]
DROP = {"2-x01","4-02","7-x04","2-58","7-34"}  # duplicates of 4-x01, 5-x01, 4-x02, 6-x09, 1-61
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
        for d,m,t,us in v["slots"]:
            chk(w["id"]+" "+m,us,d)
            day="lunes martes miércoles jueves viernes sábado domingo".split()[D.date.fromisoformat(d).weekday()]
            if re.match("lunes|martes|miércoles|jueves|viernes|sábado|domingo",m.lower()) and not (day in m.lower()): err.append((w["id"],m,d,day))
    chk(w["id"]+" week",[u for _,u in w["week"]]); chk(w["id"]+" alt",[w["rain"],w["free"],w["study"][1]])
    for k in (w["rain"],w["free"],w["study"][1]):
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
json.dump([dict(w=P.W,book=P.BOOK,wish=P.WISH,pract=P.PRACT)],open("plan.json","w"),ensure_ascii=False,indent=1)

# --- workbook, same layout as the previous agenda ---
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
DAY="Lun Mar Mié Jue Vie Sáb Dom".split(); LV=dict(A="Organizador",B="Publicada",C="Solo terceros",D="Fecha estimada")
CAT=dict(deporte="Deporte",expo="Exposición",festival="Festival",salon="Salón",musica="Música",escena="Teatro y danza",gastronomia="Gastronomía",juegos="Juegos",paseo="Paseo",escapada="Escapada",practico="Práctico")
wb=Workbook(); wb.remove(wb.active)
def sheet(name,head,widths,rows,datecols=()):
    ws=wb.create_sheet(name); ws.append(head)
    for c in ws[1]: c.font=Font(bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor="0A3AA0"); c.alignment=Alignment(vertical="center",wrap_text=True)
    for r in rows: ws.append(list(r))
    for i,w in enumerate(widths): ws.column_dimensions[ws.cell(1,i+1).column_letter].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment=Alignment(vertical="top",wrap_text=True)
            if c.column in datecols: c.number_format="dd/mm/yyyy"
            if isinstance(c.value,str) and c.value.startswith("https://"): c.hyperlink=c.value; c.font=Font(color="0A3AA0",underline="single")
    ws.freeze_panes="A2"; ws.auto_filter.ref=ws.dimensions
    ws.page_setup.orientation="landscape"; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
dt=D.date.fromisoformat
def planrows():
    for w in P.W:
        for key,v in (w.get("variants") or {"":w}).items():
            opt={"a":"Si la nieve es 14–21 feb","b":"Si la nieve es 21–28 feb","":""}[key]
            for d,m,t,us in v["slots"]:
                e=ids.get(us[0]) if us else {}
                yield (w["label"],dt(d),DAY[dt(d).weekday()],m,t,"",opt,", ".join(ids[u]["title"] for u in us),e.get("book_url") or (e.get("src") or [""])[0])
sheet("Calendario Semana",["Fin de semana","Fecha","Día","Momento","PLAN","REAL","Opción","Eventos","Enlace"],[14,12,7,22,62,24,22,46,44],planrows(),(2,))
def evrow(e): return (dt(e["start"]),dt(e["end"]),e["title"],e.get("why",""),CAT[e["category"]],e.get("time",""),e.get("venue",""),e.get("area",""),e.get("price") or ("Gratis" if e.get("free") else "Sin publicar"),e.get("booking",""),"Sí" if e.get("priority")==1 else "",LV[e["level"]],e.get("dates_note",""),e.get("book_url") or e["src"][0],e["src"][0])
H=["Desde","Hasta","Evento","Descripción","Tipo","Hora","Lugar","Zona","Precio","Entradas","Imprescindible","Fuente de la fecha","Nota sobre fechas","Enlace","Fuente"]; Wd=[12,12,42,50,14,20,28,24,28,36,14,16,42,40,40]
sheet("Actividades",H,Wd,(evrow(e) for e in evs if not e.get("june")),(1,2))
sheet("Reservas",["Cuándo","Qué","Detalle","Eventos","Hecho"],[26,34,60,60,10],((a,b,c,", ".join(ids[u]["title"] for u in us),"") for a,b,c,us in P.BOOK))
sheet("Lista pendiente",["Actividad","Propuesta","Eventos","Enlace","REAL"],[30,64,56,44,20],((a,b,", ".join(ids[u]["title"] for u in us),l[1] if l else (ids[us[0]].get("book_url") or ids[us[0]]["src"][0]),"") for a,b,us,l,w in P.WISH))
sheet("Junio",H,Wd,(evrow(e) for e in evs if e.get("june")),(1,2))
wb.save("agenda-paris-2027.xlsx")
