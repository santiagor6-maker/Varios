"""Events added after the audit, corrections to validated records, sport tags and travel hints."""
import re
def ev(id,title,cat,start,end,level,src,**k): return dict(id=id,title=title,category=cat,start=start,end=end,level=level,src=src,**k)
ALL=("2027-02-13","2027-05-31")
VPR="https://www.visitparisregion.com/fr/"; SAP="https://www.sortiraparis.com/"
EXTRA=[
 ev("x-01","Juste Debout: final mundial de danza urbana","escena","2027-03-13","2027-03-14","B",["https://www.juste-debout.com/en"],dates_note="Fechas de la web oficial, leídas en un extracto del buscador. Preselecciones el 11 y 12 de marzo. El recinto aún no está anunciado.",venue="Recinto por anunciar",area="París",why="La gran cita mundial del hip-hop de baile, con batallas en directo.",booking="Entradas desde la web oficial cuando se publique el recinto",priority=2),
 ev("x-02","Final de la StarLigue de balonmano","deporte","2027-06-05","2027-06-05","B",["https://www.paris.fr/evenements/finale-daikin-starligue-2027-a-l-accor-arena-129858"],time="21:00",venue="Accor Arena",area="París 12",dates_note="Sábado 5 de junio, de 21:00 a 23:00.",why="Primera vez que el título francés se decide a partido único.",booking="billetterie.lnh.fr",priority=2,june=True),
 ev("x-03","Don Omar","musica","2027-06-25","2027-06-25","A",["https://www.accorarena.com/en/events-and-tickets/don-omar--0498e"],venue="Accor Arena",area="París 12",dates_note="La web del recinto da el viernes 25 de junio; Sortiraparis indica el 30.",why="El rey del reguetón, en su gira The Last King.",booking="Venta abierta en la web del recinto",book_url="https://www.accorarena.com/en/events-and-tickets/don-omar--0498e",priority=1,june=True),
 ev("x-04","Karol G: Viajando por el mundo Tropitour","musica","2027-07-01","2027-07-01","B",[SAP+"scenes/concert-musique/articles/344394-karol-g-en-concert-a-paris-la-defense-arena-en-juillet-2027"],venue="Plenitude Arena (antes Paris La Défense Arena)",area="Nanterre, La Défense",dates_note="Jueves 1 de julio, justo al acabar junio.",why="La artista colombiana llena la arena que tienes al lado de casa.",booking="Comprueba si quedan entradas en la web de la arena",priority=1,june=True),
 ev("x-05","Nuit Blanche: arte toda la noche","festival","2027-06-05","2027-06-06","B",["https://www.france.fr/en/event/nuit-blanche-paris-ile-de-france-all-night/"],venue="Toda la ciudad",area="París",dates_note="Fecha publicada por las oficinas de turismo; el programa de 2027 no ha salido.",date_flex="programa por anunciar",price="Gratis",free=True,why="Instalaciones y conciertos gratuitos hasta la madrugada.",priority=2,june=True),
 ev("x-06","Expozoo Paris Animal Show","salon","2027-03-19","2027-03-21","B",["https://www.viparis.com/en/news-events/events/expozoo-paris-animal-show-en6016","https://www.abcsalles.com/agenda/paris-animal-show"],venue="Paris Expo Porte de Versailles",area="París 15",dates_note="Viernes 19 a domingo 21 de marzo.",price="16 € según una agenda",why="Perros, gatos y concursos: un plan ligero de tarde.",priority=3),
 ev("x-07","Opéra-Comique: sesiones a 10 € en el Foyer","escena",*ALL,"B",["https://www.opera-comique.com/en/shows/2026-2027"],venue="Foyer Favart, Opéra-Comique",area="París 2",dates_note="Ciclo de 62 sesiones desde enero de 2027, mientras la sala principal está en obras. Mira cada fecha en la web.",date_flex="fechas sueltas",price="10 €, tarifa única",why="Ópera de cerca y barata en un salón histórico.",priority=2),
 ev("x-08","Paris Carnival Caribbean Festival","festival","2027-03-04","2027-03-07","C",["https://uk.tourisme93.com/paris-carnival-festival.html"],venue="Paris Nord Villepinte",area="Villepinte",dates_note="Solo lo publica una oficina de turismo: confirma antes de ir.",why="Carnaval caribeño con música y baile.",priority=3),
 ev("x-09","Caribbean Summer Festival","musica","2027-05-15","2027-05-15","C",["https://75.agendaculturel.fr/festival/caribbean-summer-festival-4.html"],venue="Dôme de Paris",area="París 15",dates_note="Solo en una agenda: confirma antes de comprar.",why="Noche de ritmos caribeños.",priority=3),
 ev("x-10","Karting: RKC, junto al aeródromo de Pontoise","deporte",*ALL,"B",[SAP+"en/what-to-do-in-paris/gaming/articles/342920-rkc-karting-paris-the-karting-complex-just-a-stone-s-throw-from-pontoise"],venue="RKC Karting Paris",area="Boissy-l'Aillerie",dates_note="Actividad permanente. Pide día y hora con antelación.",price="En torno a 25 € la sesión, según guías; confirma",booking="Reserva previa obligatoria",why="Cuatro circuitos, uno de ellos de 1.200 metros.",priority=2),
 ev("x-11","EVA Karting GP: kart con realidad virtual","juegos",*ALL,"B",[SAP+"en/what-to-do-in-paris/gaming/articles/335700-eva-karting-gp-mario-kart-style-racing-in-virtual-reality-on-real-karts-our-review"],venue="EVA Paris-Est",area="Montreuil",dates_note="Abierto desde el 3 de diciembre de 2026.",why="Un Mario Kart con karts de verdad y gafas de realidad virtual.",booking="Reserva en eva.gg",priority=2),
 ev("x-12","Footgolf Green Park","deporte",*ALL,"C",["https://www.funbooker.com/es/actividad/footgolf-en-morangis-91/ver"],venue="Footgolf Green Park, 39 avenue de la Croix Boisselière",area="Morangis",dates_note="Actividad permanente al aire libre; confirma apertura y horario.",price="20 € entre semana, 22 € en fin de semana",why="Golf con balón de fútbol: pendiente en tu lista.",priority=2),
 ev("x-13","Golf de Lésigny-Réveillon: probar el campo de prácticas","deporte",*ALL,"B",[VPR+"golf-de-lesigny-reveillon"],venue="Golf de Lésigny-Réveillon",area="Lésigny",dates_note="Abierto todo el año, de 8:00 a 18:00 según la oficina de turismo.",booking="Pide clase de iniciación por teléfono",why="Primera toma de contacto con el golf.",priority=3),
 ev("x-14","Barco eléctrico sin licencia en La Villette","paseo",*ALL,"B",[VPR+"marin-d-eau-douce"],venue="Marin d'Eau Douce, Bassin de la Villette",area="París 19",dates_note="Mejor desde abril; el horario de primavera de 2027 no está publicado.",price="Barco de 5 plazas desde 45 € la hora",why="Pícnic a bordo por el canal del Ourcq.",priority=2),
 ev("x-15","La Tête dans les Nuages: recreativas y bolos","juegos",*ALL,"B",[SAP+"en/what-to-do-in-paris/gaming/articles/313668-la-tete-dans-les-nuages-our-discovery-of-the-indoor-leisure-store-at-la-defense"],venue="Westfield Les 4 Temps",area="La Défense",dates_note="Actividad permanente. La ficha consultada es de 2024.",price="Entrada libre; se paga cada juego",why="Más de 150 máquinas y láser tag, a pie de casa.",priority=2),
 ev("x-16","Juego de escape en la calle, Butte-aux-Cailles","juegos",*ALL,"B",["https://ticket.parisjetaime.com/en/other-activities-and-experiences-c11/escape-game-around-street-art-at-butte-aux-cailles-266"],venue="Butte-aux-Cailles",area="París 13",dates_note="Actividad permanente, a la venta en la oficina de turismo.",why="Un barrio con arte urbano y pistas que resolver.",priority=2),
 ev("x-20","Eurostar París–Ámsterdam","practico",*ALL,"B",["https://www.eurostar.com/rw-en/travel-info/travel-planning/eurostar-fares-and-fees","https://thelocal.fr/20261214/eurostar-loses-monopoly-on-amsterdam-paris-train-line"],venue="Gare du Nord",area="París 10",dates_note="El trayecto dura desde 3 h 20. No pude comprobar la disponibilidad del 16 al 18 de abril.",price="Desde 35 € por trayecto; sube a 55–135 € al agotarse lo barato",booking="Compra cuanto antes. GoVolta vende un tren más lento desde 19 €.",why="Baja en Schiphol si duermes en Leiden o Haarlem.",priority=2),
 ev("x-21","Autobús y entrada combinada a Keukenhof","practico","2027-03-18","2027-05-09","C",["https://holland-explorer.com/combiticket-keukenhof/","https://www.amsterdamtips.com/keukenhof-transport"],venue="Línea 850 desde Haarlem, 854 desde Leiden",area="Lisse",dates_note="Precio visto en un revendedor; otra web dice que el de 2027 saldrá poco antes de la temporada.",price="33,50 € por persona, entrada y autobús",why="Evita el coche en el fin de semana con más tráfico.",priority=2),
 ev("x-22","Tren a Chaumont-sur-Loire","practico",*ALL,"B",["https://www.sncf-connect.com/en-en/train/timetables/paris/onzain","https://www.ter.sncf.com/centre-val-de-loire/decouvrir/pack-remi-3-en-1/domaine-chaumont"],venue="Paris-Austerlitz – Onzain",area="Valle del Loira",dates_note="Entre 1 h 33 y 2 h 10 según el tren (horarios de 2026). La estación está a unos 20 minutos a pie del castillo.",price="Entrada al dominio: 21 € en 2026, 17 € con el pack de tren",why="Llegas sin coche a jardines y castillo.",priority=2),
 ev("x-23","Castillo Real de Amboise","escapada",*ALL,"B",["https://www.chateau-amboise.com/en/","https://chateau-amboise.com/en/tarifs"],venue="Château royal d'Amboise",area="Amboise, valle del Loira",dates_note="Abre todos los días salvo el 1 de enero y el 25 de diciembre.",price="17,30 € (tarifa de 2026)",why="Terraza sobre el Loira y la tumba de Leonardo da Vinci.",priority=2),
]
PRICE={
 "1-08":"Desde 35 € según la web del estadio; revisa si queda esa categoría",
 "6-78":"22 a 72 €, según la agenda consultada",
 "7-14":"21 € en 2026",
 "7-04":"22 € en 2026",
 "1-11":"No lo encontré. Referencia: PSG–Brest, desde 45 €; Lens será más caro",
 "1-60":"No lo encontré. Referencia: PSG–Brest, desde 45 €",
 "1-16":"No lo encontré. Referencia: PSG–Brest, desde 45 €",
 "1-22":"No lo encontré. Referencia: PSG–Brest, desde 45 €",
 "1-35":"No lo encontré. Referencia: PSG–Brest, desde 45 €",
 "1-24":"Venta sin abrir. Referencia: Burdeos, desde 80 €; estudiantes desde 15 €",
 "1-36":"Venta sin abrir. Referencia: Burdeos, desde 80 €; estudiantes desde 15 €",
 "1-41":"Venta sin abrir. Referencia: Burdeos, desde 80 €; estudiantes desde 15 €",
 "1-30":"Venta sin abrir. Referencia: pack Brest + Lens, desde 32 €",
 "2-04":"Sin publicar. Opening Week 2026: desde unos 15–29 € según la fuente",
 "3-19":"Sin publicar para esta muestra",
}
PATCH={
 "3-37":dict(time="Mar 11:00-22:00; mié-dom 11:00-20:00",why="Excusa para ver el nuevo edificio de Jean Nouvel, con suelos móviles; abre hasta tarde los martes."),
 "3-04":dict(time="Mar-dom 10:00-19:30; vie hasta 22:00"),
 "7-11":dict(dates_note="Empieza el lunes 12 de abril; fin sin anunciar. Una previsión de afluencia de terceros marca el 11 de mayo entre los días tranquilos."),
 "6-06":dict(price="30 a 100 € en la web del teatro; las plazas más baratas ya no aparecen"),
 "6-01":dict(price="Desde 38 € en la web del teatro el 23 de diciembre"),
 "6-04":dict(price="Desde 72 € en la web del teatro el 23 de diciembre"),
 "6-26":dict(price="13 a 153 €",booking="El 23 de diciembre quedaban tres categorías para el sábado 29; el domingo 30 no mostraba entradas.",why="Lang Lang toca dos conciertos de Beethoven con una de las grandes orquestas alemanas."),
 "6-24":dict(price="26 a 36 € (Flor de Toloache)",booking="Flor de Toloache, domingo 23, seguía a la venta el 23 de diciembre. ¡Que viva México! y Lafourcade no mostraban entradas.",book_url="https://philharmoniedeparis.fr/en/activite/29183"),
 "6-23":dict(price="13 a 48 €"),"6-22":dict(price="13 a 88 €",src=["https://philharmoniedeparis.fr/en/activite/29675","https://75.agendaculturel.fr/concert/max-richter.html"]),
 "6-x03":dict(price="28 €"),"6-x04":dict(price="13 a 38 €",booking="A la venta en la web de la Philharmonie; el 23 de diciembre quedaban todas las categorías."),"6-x06":dict(price="20 a 28 €"),"6-x07":dict(price="16 €"),"6-19":dict(price="13 a 58 €"),
 "6-66":dict(book_url="https://www.cinemadureel.org/en/"),"1-11":dict(booking="La web del club aún no mostraba el botón de compra para este partido el 23 de diciembre. Reventa oficial: Ticketplace."),
}
SOLD={"6-16","6-18","6-21","6-22","6-23","6-25","6-x02","6-x03","6-x05","6-36","1-27","6-x23"}  # organiser page showed no standard tickets on 23 Dec
SPORT=[("Fútbol",r"ligue 1|ligue 2|première ligue|champions league|coupe de france: cuartos|final de la coupe de france$|nations league|parc des princes|clásico femenino|fútbol"),
 ("Rugby",r"rugby|top 14|seis naciones|champions cup"),("Baloncesto",r"basket|nanterre 92|baloncesto"),("Balonmano",r"handball|balonmano|starligue"),
 ("Tenis y pádel",r"roland-garros|tenis|pádel|racket|wta|tennis"),("Hípica",r"longchamp|auteuil|vincennes.*trot|trote|hermès|ecuestre|équestres|hípica|steeple|prix de |hipódromo|jockey|csi 5"),
 ("Atletismo y carreras",r"atletismo|marat|semi de paris|trail|10k|run\b|course du grand|indoor \(atl|carrera"),("Ciclismo",r"parís-niza|roubaix|tour de|vélo"),
 ("Motor",r"motor|heures|motogp|f1|kart|montlhéry|tour auto"),("Hockey",r"hockey"),("Voleibol",r"voleibol"),("Combate",r"mma|fighting|jiu"),("Golf",r"golf")]
SYN=[(r"flamenc","flamenco flamenca"),(r"\bjazz","jazz"),(r"kart","karts karting kart"),(r"ballet|danza|dance|bail","danza ballet baile"),(r"circo|cirque","circo cirque"),(r"vin|vino|wine","vino vinos"),(r"escape","escape room"),(r"juegos","juegos de mesa"),(r"salsa|cumbia|lafourcade|colomb|cub|latin|reguet|karol|don omar|orozco|brasil","latino latina musica latina"),(r"castillo|château","castillo castillos"),(r"ópera","opera")]
# Approximate door-to-door from the La Défense hub; own estimate, order matters.
WAY=[(r"plenitude|4 temps","A pie desde La Défense"),(r"jean-bouin","unos 40 min, metro 1 y 9 o 10"),(r"parc des princes","unos 40 min, metro 1 y 9"),(r"roland-garros|auteuil","unos 40 min, metro 1, 9 y 10"),
 (r"accor arena","unos 30 min, RER A y metro 14"),(r"adidas arena","unos 35 min, RER E y metro 12"),(r"^stade de france","unos 40 min, RER A y RER B o D"),(r"philharmonie|cité de la musique|cité des sciences|la villette","unos 40 min, RER E y metro 5 o 7"),
 (r"palais garnier","unos 15 min, RER A hasta Auber"),(r"opéra bastille","unos 30 min, metro 1 directo"),(r"grand rex","unos 30 min, RER A y metro 8 o 9"),(r"théâtre des champs","unos 25 min, metro 1 y a pie"),
 (r"grand palais","unos 20 min, metro 1 directo"),(r"petit palais|champs-élysées","unos 20 min, metro 1 directo"),(r"louvre|orangerie|jeu de paume|tuileries|bourse de commerce","unos 25 min, metro 1 directo"),(r"longchamp","unos 35 min, metro 1 hasta Porte Maillot y lanzadera gratuita en día festivo o de JeuXdi"),
 (r"louis vuitton|acclimatation","unos 20 min, metro 1 hasta Les Sablons"),(r"parc floral","unos 50 min, metro 1 directo"),(r"champerret","unos 25 min, metro 1 y autobús o metro 3"),(r"porte de versailles","unos 40 min, tranvía T2 directo"),
 (r"versailles|trianon","unos 45 min, tren L hasta Versailles Rive Droite y a pie"),(r"impressionnistes","unos 25 min, RER A hasta Rueil-Malmaison y a pie o lanzadera"),(r"manège royal","unos 30 min, RER A directo"),(r"parc de sceaux|domaine départemental de","unos 55 min, RER A y RER B"),
 (r"montreuil","unos 50 min, RER A y metro 9"),(r"grand parquet|fontainebleau","unos 1 h 20, RER A, tren R y autobús"),(r"zingaro","unos 50 min, RER A y metro 7"),(r"carreau du temple","unos 35 min, RER A y metro 3"),(r"cirque d'hiver","unos 35 min, RER A y metro 8"),
 (r"jacquemart","unos 25 min, metro 1 y a pie"),(r"gaveau|pleyel","unos 20 min, metro 1 y a pie"),(r"châtelet","unos 20 min, RER A directo"),(r"cigale","unos 30 min, RER A y metro 12"),(r"notre-dame","unos 25 min, RER A y a pie"),(r"l'olympia","unos 20 min, RER A hasta Auber y a pie"),(r"palais des congrès","unos 15 min, metro 1 directo"),(r"institut du monde arabe|jussieu|saint-bernard","unos 35 min, RER A y metro 7"),(r"luxembourg","unos 35 min, RER A y RER B")]
def enrich(e):
    s=" ".join(str(e.get(k) or "") for k in ("title","venue")).lower(); t=(s+" "+str(e.get("why") or "")).lower()
    if e["id"] in PRICE and not e.get("price"): e["price"]=PRICE[e["id"]]
    e.update(PATCH.get(e["id"],{}))
    if e["category"] in ("deporte","juegos","escapada","salon"):
        sp=[n for n,r in SPORT if re.search(r,s)]
        if sp: e["sport"]=sp[0]
    if e["id"] in SOLD:
        e["sale"]="none"; e["priority"]=max(2,e.get("priority") or 2)
        e["booking"]=("Solo quedaban palcos y VIP en la web del estadio el 23 de diciembre. Vigila billetterie.fff.fr y la reventa oficial." if e["id"]=="1-27" else "Sin entradas en la web oficial el 23 de diciembre. Vuelve a mirar por si salen devoluciones o reventa oficial.")
    kw=" ".join(w for r,w in SYN if re.search(r,t)); 
    if kw: e["kw"]=kw
    if e["category"]!="escapada":
        for r,w in WAY:
            if re.search(r,(e.get("venue") or "").lower()): e["way"]=w; break
    return e
