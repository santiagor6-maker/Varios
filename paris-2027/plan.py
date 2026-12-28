"""Curated weekend plan. Slots: (date, moment, text, [event uids]). Event facts live in the validated lists."""
S = "https://www.sortiraparis.com/en/what-to-do-in-paris"
W = [
 dict(id="f01", label="13–14 feb", name="Llegada", start="2027-02-13", end="2027-02-14",
  variants=dict(
   a=dict(away=True, budget="sin entradas de pago", title="Llegar y salir a la nieve", slots=[
     ("2027-02-13","Sábado","Llegada, compra y maletas listas. Nada con hora fija: si el vuelo se retrasa, no pierdes una entrada.",[]),
     ("2027-02-14","Domingo","Viaje a Andorra. Te pierdes el desfile lunar y el meeting de atletismo; Inglaterra–Francia se puede ver al llegar.",["1-04"])]),
   b=dict(budget="desde unos 50 €; gratis con el desfile", title="Atletismo y Año Nuevo Lunar", slots=[
     ("2027-02-13","Sábado","Llegada y cena cerca de casa. Si aterrizas con energía, Paris FC–Troyes es el partido del fin de semana (día y hora aún sin fijar).",["1-01"]),
     ("2027-02-14","Domingo, 15:00","Meeting de Paris Indoor en Bercy: una tarde de atletismo de primer nivel con entrada barata.",["2-52"]),
     ("2027-02-14","O bien, gratis","Desfile lunar del distrito 13, si se confirma el día 14: alguna guía apunta al 7 y la fecha oficial sale en enero. Después, Inglaterra–Francia en un pub a las 16:10. No da tiempo a combinarlo con el meeting.",["4-01","1-04"]),
     ("2027-02-14","O bien, 15:00, gratis","Bal Pop' en el Centquatre: baile gratis con swing manouche. Solo lo recoge una agenda: míralo en la web del centro antes de ir.",["x-208"]),
     ("2027-02-14","Extra de San Valentín, 19:00","Candlelight en el Grand Rex, una hora de música a la luz de las velas. Encaja después de cualquiera de los tres planes, aunque acaba tarde para un domingo.",["6-77"])])),
  week=[("Jazz manouche gratis el lunes","6-x37")],
  rain=('El desfile es al aire libre. A cubierto, Bruselas 1900 en el Petit Palais.', '3-10'), free="5-01", study=("Órgano gratis en Saint-Eustache, domingo a las 17:00","6-75")),
 dict(id="f02", label="19–21 feb", name="Ballet y circo", start="2027-02-19", end="2027-02-21",
  variants=dict(
   a=dict(away="alts", budget="sin entradas de pago", name="Vuelta de la nieve", title="Vuelta de la nieve", slots=[
     ("2027-02-19","Viernes 19 y sábado 20","Últimos días en Andorra.",[]),
     ("2027-02-21","Domingo","Regreso a París. Francia–Escocia es a las 16:10: solo cabe si vuelves el sábado. La venta es dudosa, así que consigue la entrada antes de cerrar el viaje.",["1-08"])]),
   b=dict(away="week", budget="desde unos 140 €", title="Palais Garnier y Cirque d'Hiver", slots=[
     ("2027-02-19","Viernes, 19:30","Correspondances nocturnes, ballet con música de Chopin, en el último invierno del Palais Garnier antes de las obras.",["6-08"]),
     ("2027-02-20","Sábado, 11:00","Art Capital en el Grand Palais. Si el Stade Français–Burdeos cae en sábado, cámbialo por el rugby.",["5-03","1-07"]),
     ("2027-02-20","Sábado, 14:00 por confirmar","Cirque d'Hiver Bouglione, pendiente en tu lista. Termina el 7 de marzo, así que es tu mejor tarde para verlo. Confirma la hora; si no, el sábado 6 de marzo.",["6-78"]),
     ("2027-02-20","Día por fijar","Fútbol, si prefieres estadio: PSG–Brest, de los partidos con menos demanda. Puede caer entre el viernes y el domingo.",["1-05"]),
     ("2027-02-20","O bien, sábado 21:00","Montuno, dos, tres: música cubana en directo por 10 € en Le Melville. Solo si no madrugas para la nieve.",["x-213"]),
     ("2027-02-21","Domingo","Salida a la nieve. Si al final no viajas esa semana, este es el día de Francia–Escocia en el Stade de France, si consigues entrada: en diciembre no había venta general.",["1-08"])])),
  week=[('Ezra Collective, jazz para bailar, el miércoles 24 en el Zénith', 'x-138'),("Werther en la Bastilla el 22 o el 25 de febrero","6-01"),("Órgano en Notre-Dame el martes 23","6-70"),("La Fondation Cartier, nueva sede frente al Louvre: Mahama termina el 28","3-37")],
  rain=('Todo es a cubierto salvo el rugby. Tarde alternativa en la Alhambra del Instituto del Mundo Árabe.', '3-42'), free="x-163", study=("Marie Laurencin en el Luxemburgo: abre todos los días","3-20")),
 dict(id="f03", label="26–28 feb", name="PSG–Lens", start="2027-02-26", end="2027-02-28",
  variants=dict(
   a=dict(budget="desde unos 235 €, o 275 € con Cumbia Ya!; Vallotton y el PSG van a precio de referencia, y Lens costará más", title="Billie Holiday, circo y PSG–Lens", slots=[
     ("2027-02-26","Viernes, hasta las 21:00","Vallotton abre ese día en el Jacquemart-André, con nocturna. Deja el Louvre para el viernes gratuito del 5 de marzo.",["3-19"]),
     ("2027-02-27","Sábado, 10:00","Exposición de Billie Holiday en la Philharmonie, con reserva. Los conciertos de ese fin de semana ya no mostraban entradas: mira si hay devoluciones.",["6-17","6-x03"]),
     ("2027-02-27","Sábado, tarde","Cirque d'Hiver Bouglione, pendiente en tu lista. Termina una semana después. Si prefieres caballos, Les Folies Gruss sigue hasta el 28 de marzo.",["6-78","x-43"]),
     ("2027-02-27","Si se confirma, sábado 21:30","Cumbia Ya!, orquesta colombiana de once músicos, en el Studio de l'Ermitage. Compra pronto, caben unas 250 personas, y confirma la fecha con la sala. Si falla, una agenda anuncia otra el 27 de marzo.",["x-59"]),
     ("2027-02-28","Domingo, 11:00","Fondation Louis Vuitton: Fayet termina el 8 de marzo.",["3-11"]),
     ("2027-02-28","Domingo, 20:45","PSG–Lens, con hora ya fijada por el club. A la vuelta evita el tramo central del RER A.",["1-11","7-65"])]),
   b=dict(away="alts", budget="desde unos 90 € a precio de referencia; Lens costará más", title="Vuelta de la nieve y PSG–Lens", slots=[
     ("2027-02-26","Viernes","Últimos días de esquí, hasta el sábado.",[]),
     ("2027-02-27","Si vuelves el sábado","Si la sala confirma la fecha, Cumbia Ya! toca esa noche a las 21:30. No adelantes la vuelta por esto: si no llegas, una agenda anuncia otra fecha el 27 de marzo.",["x-59"]),
     ("2027-02-28","Si llegas pronto y sin fútbol","Fayet en la Fondation Louis Vuitton: le queda una semana.",["3-11"]),
     ("2027-02-28","Domingo, 20:45","PSG–Lens solo si llegas a París antes de las 18:00. Compra la entrada después del billete de vuelta.",["1-11","7-65"])])),
  week=[('Chris Potter, saxo de jazz, el miércoles 3', 'x-71'),("Filarmónica Joven de Colombia el martes 2","6-x04"),("Balonmano: PSG–Füchse Berlin el miércoles 3, desde 10 €. Vuelve en metro 14 y 1, porque esa noche el RER A central cierra a las 23:00","2-40"),("Salón de la Agricultura, mejor martes o jueves","5-06")],
  rain=('El plan ya es a cubierto. Si te sobra tiempo en La Villette, la muestra de magia está al lado de la Philharmonie.', '3-32'), free="3-64", study=("Órgano gratis en Saint-Eustache, domingo a las 17:00","6-75")),
 dict(id="f04", label="5–7 mar", name="Louvre y Chatou", start="2027-03-05", end="2027-03-07", budget="desde unos 45 €, más lo que tomes en el pub", title="Louvre y Versalles gratis, Chatou y baloncesto",
  slots=[
   ("2027-03-05","Viernes, 18:00–21:00","Noche gratuita del Louvre. Reserva franja unos días antes: la última entrada es a las 20:00.",["3-69"]),
   ("2027-03-06","Sábado, 10:00","Foire de Chatou: antigüedades y jamones en la isla de los impresionistas, directo en RER A desde La Défense.",["5-08"]),
   ("2027-03-06","Sábado, 15:10","Italia–Francia, Seis Naciones, en un pub.",["1-15"]),
   ("2027-03-06","O bien, si la liga lo pone en sábado","Cambia el pub por el estadio: PSG–Rennes primero y, si no hay entradas, Paris FC–Brest.",["1-16","1-14"]),
   ("2027-03-06","O bien, sábado","Boléro del Béjart Ballet en La Seine Musicale, hasta el domingo. Si el fútbol no te cuadra, es el mejor plan de la noche; no está en el presupuesto.",["x-185"]),
   ("2027-03-06","O bien, sábado 21:00","Noche cubana por 10 €: Marta Domingo toca son, salsa y rumba en Le Melville, junto a los Campos Elíseos. Más jazz: Jorge Vistel en Le Baiser Salé, a las 19:00 y a las 21:00.",["x-214","x-215"]),
   ("2027-03-07","Domingo, primera hora","Versalles gratis por última vez en la temporada, con franja reservada. Primero el palacio y, desde las 12:00, el Petit Trianon: es el último día de la muestra de Sofia Coppola.",["3-68","3-50"]),
   ("2027-03-07","Domingo, 20:00","Nanterre 92–ASVEL en la Plenitude Arena: baloncesto en una arena gigante y a pie de casa.",["2-34"])],
  week=[("Circo aéreo sin palabras: La Chute des Anges, hasta el 21","x-201"),('Orchestra Baobab, el miércoles 10 en el Casino de Paris', 'x-100'),('O esa misma noche, marimba del Pacífico colombiano con Juan Carlos Arrechea','x-230'),("Au Fil des Voix, músicas del mundo del 8 al 20","x-50"),("Paris Basketball–Panathinaikos el jueves 11","2-23"),("El anillo del nibelungo, por jornadas","6-15"),("Champions: posible partido del PSG en casa","1-21")],
  rain=('En lugar de Chatou, último fin de semana de Fayet en la Fondation Louis Vuitton.', '3-11'), free="2-18", study=("Primer domingo gratis en Orsay o la Orangerie, con reserva","3-65")),
 dict(id="f05", notice="Kyo toca en la Plenitude Arena, junto a casa, el sábado 13 a las 20:00. Cuenta con mucha gente en la estación de La Défense a la salida, hacia las 22:30.", label="12–14 mar", name="Eliades Ochoa", start="2027-03-12", end="2027-03-14", budget="desde unos 155 € comprando la barbacoa este año; 165 € desde enero", title="Barbacoa, vino y Eliades Ochoa",
  slots=[
   ("2027-03-12","Viernes, 20:30","Hamilton de Holanda, mandolina brasileña en la Salle Gaveau.",["6-51"]),
   ("2027-03-12","O bien, viernes noche","Más barato y para bailar: La Cumbia del Infinito, en un barco. Si te apetece flamenco, el pianista Chico Pérez en La Scala.",["x-62","x-224"]),
   ("2027-03-13","Sábado, mediodía","Barbecue Expo en el Parc Floral. El pase cuesta 10 € hasta el 31 de diciembre y 15 € después.",["5-12"]),
   ("2027-03-13","Sábado, 20:00","Eliades Ochoa, de Buena Vista Social Club, en el Grand Rex.",["6-50"]),
   ("2027-03-13","O bien, sábado noche","Si Eliades se agota: Au Fil des Voix en el Trianon, o Irlanda–Francia en un pub a las 21:10.",["x-51","1-20"]),
   ("2027-03-14","Domingo","Feria de vinos en Saint-Germain-en-Laye. Ya conoces la ciudad; esta vez vas a catar, en las antiguas caballerizas reales. Si no fuiste a Chatou, queda de camino y es su último día.",["5-14","5-08"])],
  week=[("Escapada opcional a las Fallas, del 15 al 19 de marzo","7-20"),("Banlieues Bleues, jazz hasta el 2 de abril","6-67"),("San Patricio, miércoles 17","4-07")],
  rain=('En lugar de Chatou, biombos japoneses en el Guimet.', '3-26'), free="3-62", study=("Exposición sobre tenis femenino en Roland-Garros","3-52")),
 dict(id="f06", label="19–21 mar", name="Vinos y ballet", start="2027-03-19", end="2027-03-21", budget="desde unos 130 €; con el PSG en lugar del jazz, 180 € a precio de referencia", title="Joffrey Ballet, jazz, vinos y karts",
  slots=[
   ("2027-03-19","Viernes, 19:30","The Joffrey Ballet en el Théâtre des Champs-Élysées.",["6-27"]),
   ("2027-03-20","Sábado, mediodía","Salón de los Viñadores Independientes en Champerret. Lleva carrito para las botellas y ve comido.",["5-17"]),
   ("2027-03-20","Sábado, 20:00","Mande-Jazz Ensemble con el pianista Mario Canonge, jazz africano y antillano, en la Cité de la musique.",["6-x06"]),
   ("2027-03-20","O bien, sábado noche","Clausura de Au Fil des Voix, con Kolinga y Edmony Krater, en el Cabaret Sauvage.",["x-52"]),
   ("2027-03-20","O bien, si la liga lo pone en sábado","PSG–Estrasburgo o, si no, Stade Français–Pau. Espera a que salgan los horarios antes de comprar el concierto.",["1-22","1-24"]),
   ("2027-03-21","Domingo, mañana","Brocante de diseño, un mercadillo de antigüedades y vintage, junto a Jussieu.",["5-20"]),
   ("2027-03-21","Domingo, tarde","Karts, por fin: carreras con karts de verdad y gafas de realidad virtual en EVA, en Montreuil, en metro 9. Reserva la sesión.",["x-11"]),
   ("2027-03-21","O bien, domingo tarde","Les Folies Gruss, circo con caballos en el Bois de Boulogne: es su penúltimo domingo. Mira el horario. Por menos dinero, cine a 5 € si se confirma el Printemps du Cinéma.",["x-43","6-65"])],
  week=[('Emmet Cohen, piano de jazz, el jueves 25', 'x-73'),("L'Elisir d'amore en la Bastilla desde el 23 de marzo","6-06"),("Paris Basketball–Olimpia Milano el martes 23","2-25"),("Marcel Duchamp en el Grand Palais","3-04")],
  rain=('En lugar de la brocante, la Alhambra: el Instituto del Mundo Árabe está enfrente.', '3-42'), free="4-08", study=("Johanna Calle, artista colombiana, en LE BAL","x-209")),
 dict(id="f07", notice="Ferré Gola canta en la Plenitude Arena, junto a casa, el sábado 27 a las 20:00. Cuenta con mucha gente en la estación de La Défense a la salida, hacia las 22:30.", label="26–29 mar", name="Pascua", start="2027-03-26", end="2027-03-29", budget="desde unos 120 €; 210 € con Star Wars", title="Pascua: Versalles y Francia–España",
  slots=[
   ("2027-03-26","Viernes, 19:30","L'Elisir d'amore, la ópera más ligera de la temporada.",["6-06"]),
   ("2027-03-27","Sábado, mañana","Arranca la temporada de fuentes y música en los jardines de Versalles. Esos días cierran a las 17:30.",["4-11"]),
   ("2027-03-27","Sábado, 20:15","Final masculina de la Copa de Francia de voleibol en la Adidas Arena, desde 15 €.",["2-48"]),
   ("2027-03-27","O bien, si se confirma","La segunda fecha de Cumbia Ya!: si la sala la publica, cambia el voleibol por la cumbia.",["x-60"]),
   ("2027-03-28","O bien, domingo 15:00 o 18:00","Star Wars con orquesta en directo en el Zénith, 50 años después del estreno. Las fuentes no coinciden en la hora: si es a las 18:00, acaba hacia las 20:30 y no llegas al partido, así que elige uno de los dos. Ve en metro 1 y 5: ese fin de semana el RER E no cruza París. Esa madrugada se adelanta el reloj.",["6-61","7-56","7-x01"]),
   ("2027-03-28","Domingo, 20:45","Francia–España, en un bar con pantalla. Recibiste el correo de venta: prueba primero si ese acceso sigue activo. Si no, para el estadio solo queda la reventa oficial.",["1-27"]),
   ("2027-03-29","Lunes festivo","Foire du Trône, la feria de atracciones del bosque de Vincennes: entrada libre y pagas solo lo que montes. Al lado, en el Parc Floral, Salon Vivre Autrement gratis con registro.",["5-22","5-21"])],
  week=[('Estreno del Centre Pompidou Francilien en Massy, con el día por anunciar', 'x-137'),('CLaP, cine latinoamericano, desde el martes 30', 'x-70'),("30 de marzo, 10:00: venta de Roland-Garros","2-02"),("Company, musical de Sondheim en inglés","6-31"),("La Orangerie celebra su centenario desde el 31","3-08")],
  rain=('En lugar de los jardines, quédate dentro del palacio de Versalles.', '3-49'), free="x-162", study=("Józef Czapski en el Museo de Arte Moderno","3-14")),
 dict(id="f08", notice="El Star Academy Tour pasa en la Plenitude Arena, junto a casa, el sábado 3 a las 20:00. Cuenta con mucha gente en la estación de La Défense a la salida, hacia las 22:30.", label="2–4 abr", name="Derbi y maratón", start="2027-04-02", end="2027-04-04", budget="desde unos 20 €, más el derbi, con precio sin publicar", title="Derbi de París y maratón",
  slots=[
   ("2027-04-02","Viernes, 18:00–21:00","Noche gratuita del Louvre. Reserva franja unos días antes: la última entrada es a las 20:00.",["3-70"]),
   ("2027-04-03","Sábado, mediodía","Urban Art Fair en el Carreau du Temple; si buscas algo más grande, Art Paris en el Grand Palais.",["5-26","5-25"]),
   ("2027-04-03","Día por fijar","Paris FC–PSG en Jean-Bouin, entre el viernes 2 y el domingo 4. Reserva el hueco y mueve lo demás. El RER E no cruza París el 3 ni el 4.",["1-30"]),
   ("2027-04-03","O bien, sábado noche","Si el derbi no cae en sábado, Company, el musical de Sondheim, en el Châtelet.",["6-31"]),
   ("2027-04-04","Domingo, mañana","La 50.ª edición del maratón: mira la salida en los Campos Elíseos o la zona de animación de la place de Varsovie, frente a la Torre Eiffel. El recorrido es nuevo y ya no pasa por el bosque de Vincennes.",["2-07"]),
   ("2027-04-04","Domingo, tarde","Museo gratis del primer domingo con reserva previa.",["3-66"])],
  week=[("Paris Basketball–FC Barcelona el jueves 8","2-29"),("Aura, luz y música en los Invalides","x-55"),("Champions: posibles cuartos del PSG","1-31")],
  rain=('Después de ver un rato del maratón, Duchamp en el Grand Palais queda junto a los Campos Elíseos.', '3-04'), free="3-63", study=("Es el fin de semana más fácil de vaciar: todo es gratis o barato, salvo el derbi. Para una pausa, paseo bajo los cerezos del Jardin des Plantes","4-14")),
 dict(id="f09", label="9–11 abr", name="Maalouf", start="2027-04-09", end="2027-04-11", budget="desde unos 200 €, casi todo por Maalouf", title="Maalouf, baile latino gratis y juegos de mesa",
  slots=[
   ("2027-04-09","Viernes, 20:30","«Por un puñado de dólares» con orquesta en el Grand Rex.",["6-62"]),
   ("2027-04-10","Sábado, 9:30–16:00","Ludiverse en Montreuil: juegos de mesa, rol y miniaturas. Confirma la fecha en su web antes de comprar. Si cambia, hay noche de juegos gratis de La Vie en Jeux todos los miércoles. Sal antes de las 16:00.",["5-32","5-x04"]),
   ("2027-04-10","Sábado, 20:00","Ibrahim Maalouf celebra 20 años de directo en la Plenitude Arena, al lado de casa.",["6-x08"]),
   ("2027-04-11","Domingo, mañana","Hanami en el Parc de Sceaux si los cerezos acompañan. En 2026 hizo falta reserva gratuita.",["4-13"]),
   ("2027-04-11","Domingo, 15:00","Bal Pop' en el Centquatre: baile gratis con Eddy y Son Picante, que toca salsa, son cubano y vallenato.",["x-61"]),
   ("2027-04-11","O bien, domingo 14:00","Carreras en ParisLongchamp. Queda al otro lado de la ciudad: sustituye a los cerezos y al baile, no se suma. Ese día es la primera vuelta de las presidenciales: ambiente especial y posibles concentraciones por la noche.",["2-66","7-53"])],
  week=[("Congreso de Salsa de París, del 6 al 11 de abril","6-56"),("«America!», música de Hollywood, 14 y 15 de abril","6-19"),("Giverny entre semana, a primera hora","7-01"),("Amazonas, en el Louvre desde el 14","3-02")],
  rain=('En lugar de Sceaux o Longchamp, la Orangerie: 1927 y los nenúfares.', '3-08'), free="4-14", study=("Leonor Fini en el Museo de Arte Moderno","3-13")),
 dict(id="f10", label="16–18 abr", name="Tulipanes", start="2027-04-16", end="2027-04-18", budget="unos 600–1.000 €: tren 140–400 €, dos noches 300–400 €, Keukenhof 67 € y comidas", title="Escapada: desfile de flores en Holanda",
  slots=[
   ("2027-04-16","Viernes, tarde","Eurostar a media tarde desde la Gare du Nord; el viaje dura unas 3 h 20. Cae en las vacaciones escolares de París, del 3 al 19 de abril: más fácil para librar, pero con trenes más caros. Si aun así tienes clase o trabajo el viernes, busca uno de última hora o sal el sábado temprano, que el desfile acaba de noche. Baja en Schiphol y duerme en Haarlem: allí termina el desfile y sale el autobús a Keukenhof.",["x-20"]),
   ("2027-04-17","Sábado","Bloemencorso: 80.º desfile de carrozas entre Noordwijk y Haarlem. Con base en Haarlem, pasea por la ciudad y ve la llegada, hacia las 21:00. Si prefieres verlo de día, acércate a Lisse o Hillegom antes del corte de carreteras.",["7-25"]),
   ("2027-04-18","Domingo","Autobús 850 a Keukenhof para la apertura de las 8:00, carrozas expuestas en Haarlem hasta las 17:00 y tren de vuelta a última hora.",["7-24","x-21"]),
   ("2027-04-17","Si te quedas en París","PSG–Lille o Stade Français–Clermont, Rhum Fest y castillos de noche.",["1-35","1-36","5-36","4-16"]),
   ("2027-04-18","Domingo en París, 20:00","Snarky Puppy en la Salle Pleyel.",["6-x25"])],
  week=[('Realidad virtual en NewImages, del 21 al 25 de abril', 'x-149'),('Lucía La Bronce, flamenco en Suresnes, el jueves 22', 'x-64'),("The Broad en la Fondation Louis Vuitton desde el 21","3-x01"),("Salto ecuestre en Fontainebleau, entrada libre","2-54")],
  rain=('El desfile sale aunque llueva: lleva impermeable. En París, Amazonas en el Louvre.', '3-02'), free="x-56", study=("Arte urbano gratis en un barco junto al puente de los Inválidos","x-162")),
 dict(id="f11", notice="Olivia Rodrigo canta en la Plenitude Arena, junto a casa, el viernes 23 y el sábado 24 a las 20:00. Cuenta con mucha gente en la estación de La Défense a la salida, hacia las 22:30, justo cuando vuelves de La Cigale el viernes.", label="23–25 abr", name="Derbi de rugby", start="2027-04-23", end="2027-04-25", budget="desde unos 260 €; el rugby supone 160 € a precio de referencia y baja mucho con tarifa de estudiante. Sin contar el Café Festival, con tarifa por publicar", title="Cumbia, derbi de rugby y Fontainebleau",
  slots=[
   ("2027-04-23","Viernes, 20:00","La Yegros, cumbia electrónica, en La Cigale.",["6-52"]),
   ("2027-04-23","O bien, viernes noche","Guitarra flamenca: Dani de Morón en La Scala.",["x-225"]),
   ("2027-04-24","Sábado, mediodía","Paris Café Festival en el Carreau du Temple. Coinciden dos fuentes en la fecha; la venta aún no está abierta.",["5-39"]),
   ("2027-04-24","Día por fijar","Stade Français–Racing 92, el derbi parisino. Comparte estadio con Paris FC–Lens: no se jugarán a la vez, así que elige cuando salgan los horarios. Si el derbi cae en domingo, ve a Fontainebleau el sábado.",["1-41","1-39"]),
   ("2027-04-24","O bien, sábado","Finales de la Copa de Francia de baloncesto en Bercy, si el derbi se juega otro día: la femenina a las 15:30 y la masculina a las 18:30.",["2-39"]),
   ("2027-04-24","O bien, sábado 19:00","Elba Ramalho, forró brasileño para bailar, en el New Morning.",["6-53"]),
   ("2027-04-25","Domingo","Último día del CSI 5* de salto en Fontainebleau, con entrada libre. Ya conoces la ciudad; esta vez vas por los caballos y el Napoleón de LEGO. Segunda vuelta electoral esa tarde.",["2-54","3-57","7-54"])],
  week=[('Chucho Valdés en el Châtelet, miércoles 28: el concierto de la semana', 'x-58'),("Joyaux, de Balanchine, martes 27 o jueves 29","6-09"),("Notre-Dame: música francesa el martes 27","6-73"),("El Gran Trianón de Luis XIV","3-x09")],
  rain=('El concurso sigue con lluvia. Dentro del castillo tienes el Napoleón de LEGO.', '3-57'), free="5-38", study=("Lucy McKenzie en el Palais Galliera, desde el sábado","3-18")),
 dict(id="f12", label="30 abr–2 may", name="Ricky Gervais", start="2027-04-30", end="2027-05-02", budget="desde unos 170 €", title="Ricky Gervais, Foire de Paris y footgolf",
  slots=[
   ("2027-04-30","Viernes, 19:30","Ricky Gervais en Bercy, monólogo en inglés.",["6-43"]),
   ("2027-05-01","Sábado festivo","Foire de Paris y Concours Lépine. Casi todos los museos cierran el 1 de mayo; confirma transporte y horarios.",["5-41","7-57"]),
   ("2027-05-02","Domingo, mañana","Footgolf en Morangis, por fin: golf con balón de fútbol. Reserva. Queda al sur de París, cerca de Orly, y sin coche conviene un taxi desde la estación.",["x-12"]),
   ("2027-05-02","O bien, domingo 14:00","Prix Ganay en ParisLongchamp.",["2-67"])],
  week=[('La Salida, ballet flamenco, el martes 4', 'x-63'),("U2 en el Stade de France el miércoles 5","6-45"),("John Legend en L'Olympia, 3 y 4 de mayo","6-x32"),("Kinky Boots, hasta el domingo 9","x-53"),("Champions: posibles semifinales del PSG","1-42")],
  rain=('En lugar del footgolf o de Longchamp, circo clásico el domingo a las 15:00: Arbre, de los Bormann. Confirma antes la función.', 'x-170'), free="3-67", study=("Campos Elíseos sin coches el domingo","4-x05")),
 dict(id="f13", notice="Céline Dion llena la Plenitude Arena, junto a casa, a las 19:30: el sábado 8, la noche en que vuelves del Loira. Evita la estación de La Défense a la salida del concierto, hacia las 22:00–23:00.", label="6–9 may", name="Ascensión", start="2027-05-06", end="2027-05-09", budget="unos 320–470 €: el Loira con trenes, una noche, entradas y comidas, más JeuXdi; U2 aparte, desde 84 € por persona", title="Puente: Loira y carreras; U2 si hay entradas",
  slots=[
   ("2027-05-06","Jueves festivo, tarde","JeuXdi en ParisLongchamp: carreras y DJ al atardecer. Confirma que haya sesión el 6; algunas ofertas empiezan el 13.",["2-x02","7-58"]),
   ("2027-05-06","O bien, si no hay carreras","La Foire de Paris abre ese festivo de 10:00 a 19:00. Entrada, 14 € en línea.",["5-41"]),
   ("2027-05-07","Viernes","Tren desde Austerlitz hasta Onzain y unos 20 minutos a pie, o en lanzadera si circula, hasta el festival de jardines de Chaumont. Por la tarde, tren regional a Amboise para dormir allí. Es puente: reserva pronto.",["7-14","x-22"]),
   ("2027-05-08","Sábado festivo","Castillo Real de Amboise a primera hora y, si quieres más, el Clos Lucé de Leonardo a pie. Vuelta a París por la tarde.",["x-23"]),
   ("2027-05-09","Domingo, noche","U2 en el Stade de France, si aún queda venta normal. Sin entrada, a las 20:00 tienes Paris Basketball–Nanterre 92. Si alquilas coche, de día hay coches de preguerra en Montlhéry; en transporte público no compensa.",["6-45","2-62","2-33"])],
  week=[('Molière y Lully en el teatro del Palacio de Versalles, del 11 al 16', 'x-142'),('Kurt Elling, voz de jazz, el martes 11', 'x-76'),('Rogê, samba de Río, el jueves 13', 'x-66'),("Disneyland: entre semana, mejor que en puente","7-11"),("Vivaldi y hip-hop, 10, 11 o 13 de mayo","6-28"),("Colección Bemberg en el Grand Palais","3-05")],
  rain=('En el Loira, refúgiate en el castillo de Amboise. En París, la Foire de Paris sigue abierta.', '5-41'), freetext="Solo si no viajas al Loira: el Louvre, el viernes por la noche.", free="3-71", study=("Solange Pessoa y Kishio Suga en la Fondation Cartier","3-38")),
 dict(id="f14", notice="Céline Dion llena la Plenitude Arena, junto a casa, a las 19:30: el viernes 14 y el sábado 15. Evita la estación de La Défense a la salida del concierto, hacia las 22:00–23:00.", label="14–17 may", name="Pentecostés", start="2027-05-14", end="2027-05-17", budget="desde unos 195 €, sin Vaux-le-Vicomte", title="Puente: ballet, balonmano, pintura y tenis",
  slots=[
   ("2027-05-14","Viernes, 19:30","La Fille mal gardée en el Palais Garnier, que cierra su escenario en julio durante cinco años.",["6-11"]),
   ("2027-05-15","Sábado, 10:30–19:15","Finales de la Copa de Francia de balonmano en Bercy. El orden de los partidos aún no está publicado: mira cuáles te interesan. Las finales siguen el domingo de 9:30 a 17:30.",["2-47"]),
   ("2027-05-15","O bien, sábado desde las 17:00","En lugar del balonmano, Vaux-le-Vicomte a la luz de las velas, si confirma que abre ese sábado. Cuenta casi dos horas de ida y comprueba antes la lanzadera y el último tren de vuelta. La final de la Coupe de France es ese mismo día en el Stade de France: solo da tiempo a una de las tres cosas.",["7-04","1-50"]),
   ("2027-05-16","Domingo","Colección Bemberg en el Grand Palais: de Veronés a Bonnard, recién abierta. Reserva hora; la venta empieza el 19 de enero.",["3-05"]),
   ("2027-05-16","O bien, domingo al aire libre","En cuanto uno confirme fecha, merece más que el museo: el festival aéreo de La Ferté-Alais o las Journées des Plantes de Chantilly. Ya viste el castillo; esto es un gran mercado de flores en el parque.",["7-12","4-18"]),
   ("2027-05-17","Lunes festivo","Primer día de la Opening Week de Roland-Garros: clasificación, pistas anexas y precios contenidos. Del 15 al 17 el RER E no cruza París.",["2-03","7-x01"])],
  week=[("Ricardo Arjona en L'Olympia, miércoles 19: confirma la fecha y reserva pronto","x-184"),("Resto de la Opening Week, hasta el viernes 21","2-03"),("JeuXdi en Longchamp, jueves 20","2-x02"),("Jazz à Saint-Germain-des-Prés","6-68")],
  rain=('Solo el tenis queda al aire libre. Si llueve el lunes, el Louvre abre: «L’Objet», su muestra con el Pompidou.', '3-01'), free="5-45", study=("Especias y océano Índico en el Guimet","3-27")),
 dict(id="f15", notice="Céline Dion llena la Plenitude Arena, junto a casa, a las 19:30: el viernes 21 y el sábado 22. Evita la estación de La Défense a la salida del concierto, hacia las 22:00–23:00.", label="21–23 may", name="Flamenco y mariachi", start="2027-05-21", end="2027-05-23", budget="desde unos 140 €, 30 € menos si ya viste Billie Holiday en febrero; 250 € con el ballet. El hipódromo va aparte", title="Flamenco, noche de museos, Gran Steeple y mariachi",
  slots=[
   ("2027-05-21","Viernes, 21:15","Joselito Acedo, guitarra flamenca en La Scala.",["6-57"]),
   ("2027-05-22","Sábado, 11:00","Exposición de Billie Holiday en la Philharmonie, si no la viste en febrero.",["6-17"]),
   ("2027-05-22","Opcional, sábado de día","Journée Yannick Noah en Roland-Garros, solo si compraste el 30 de marzo.",["2-04"]),
   ("2027-05-22","Sábado, noche","Noche Europea de los Museos: entrada gratis y actividades hasta tarde. Está prevista para ese sábado; el programa sale en primavera.",["3-74"]),
   ("2027-05-22","O bien, sábado 20:00","London City Ballet con «El pájaro de fuego», en Le 13e Art. Suma unos 110 € para dos.",["x-183"]),
   ("2027-05-22","Si se confirma, sábado noche","Paris Salsa Festival con Maykel Blanco y su Salsa Mayor, en lugar de los museos. Solo lo anuncia su propia página de venta y la entrada no se devuelve: no compres hasta ver el cartel también en la web del artista o de la sala. Natalia Lafourcade toca a la misma hora en la Philharmonie, pero ya no mostraba entradas.",["6-55","6-23"]),
   ("2027-05-23","Domingo, tarde","Grand Steeple-Chase en Auteuil. Si te toca Roland-Garros en el sorteo, el cuadro principal empieza ese mismo día.",["2-69","2-05"]),
   ("2027-05-23","Domingo, 19:00","Flor de Toloache, mariachi de mujeres de Nueva York, en la Philharmonie. Mira la hora de la gran carrera para salir de Auteuil a tiempo.",["6-24"])],
  week=[('Semanas de América Latina y el Caribe, con fechas aún por anunciar', 'x-148'),("Ana Carla Maza en L'Olympia el martes 25","6-54"),("Circulation(s), fotografía en el CENTQUATRE","x-38"),("The Tokyo Ballet en Garnier, del 26 al 29","6-12"),("JeuXdi, jueves 27","2-x02")],
  rain=('En lugar de Roland-Garros o Auteuil, William Klein en el Jeu de Paume.', '3-39'), free="4-20", study=("Reyes y reinas de África en el Quai Branly","3-23")),
 dict(id="f16", notice="Céline Dion llena la Plenitude Arena, junto a casa, a las 19:30: el viernes 28 y el sábado 29. Evita la estación de La Défense a la salida del concierto, hacia las 22:00–23:00.", weekname="También esos días", label="28–31 may", name="Despedida", start="2027-05-28", end="2027-05-31", budget="desde unos 145 €, con el PSG a precio de referencia y sin el baile de Versalles", title="Magia, último partido y arte gratis",
  slots=[
   ("2027-05-28","Viernes, 20:00","Noche de magia nueva en La Villette, con la compañía 14:20: ilusionismo, teatro y luz.",["x-80"]),
   ("2027-05-28","O bien, viernes 19:30","The Tokyo Ballet: última noche en el Palais Garnier antes de las obras.",["6-12"]),
   ("2027-05-28","O bien, escapada de rugby","Gran final mundial de rugby 7 en Burdeos, tres días, con pases de dos desde 39 €. Está a unas dos horas en TGV y sustituye a todo el fin de semana.",["1-59"]),
   ("2027-05-29","Sábado, tarde","Expo4Art, feria de arte gratuita en el Marais.",["4-x12"]),
   ("2027-05-29","O bien, sábado en la calle","Printemps des Rues, artes de calle gratis junto al canal, si confirma la fecha.",["4-25"]),
   ("2027-05-29","Sábado, hora por fijar","PSG–Toulouse, última jornada de liga.",["1-60"]),
   ("2027-05-29","O bien, sábado 20:00","Lang Lang toca Beethoven en la Philharmonie.",["6-26"]),
   ("2027-05-30","Domingo","Roland-Garros si tienes entrada. Si no, Festival Jogging en el Carreau du Temple, con entrada libre.",["2-05","4-x11"]),
   ("2027-05-31","Lunes","Cierre y maletas para junio. Capricho aparte: el baile barroco de Versalles, desde 360 € y con traje obligatorio.",["4-28"])],
  week=[('Semanas de América Latina y el Caribe, con fechas aún por anunciar', 'x-148'),("Paris Beer Festival, finales de mayo","5-47")],
  rain=('En lugar del Festival Jogging, «Tiburón» en la Cinémathèque.', '3-x02'), free="x-219", study=("Fotografía en el Musée de la Vie romantique","x-178")),
]
# (when, title, text, [uids])
BOOK = [
 ("Antes del 31 de diciembre","Pase de Barbecue Expo","Cuesta 10 € hasta ese día; luego sube a 15 €.",["5-12"]),
 ("Ya: poca oferta","Conciertos que más encajan contigo","Son la primera compra que haría. Seguían a la venta el 23 de diciembre, salvo Chucho Valdés, cuya taquilla daba señales contradictorias: empieza por él.",["x-58","x-100","6-x04","6-24","6-50","6-19"]),
 ("Ya, en cuanto lo confirmes","Ricardo Arjona y Cumbia Ya!","Pregunta la fecha a la sala antes de pagar: a L'Olympia por Arjona, que solo recoge una agenda, y al Studio de l'Ermitage por Cumbia Ya!, que caben unas 250 personas.",["x-184","x-59"]),
 ("Ya: en venta","Deporte con fecha cerrada","Puedes comprar sin riesgo de que la liga cambie el día.",["2-52","2-40","2-34","2-47","2-48"]),
 ("Ya: en venta","Ópera, danza y circo del plan","En Garnier, evita las plazas de 10 y 12 €: casi no se ve.",["6-06","6-08","6-11","6-12","6-78","x-43","6-27"]),
 ("Esta semana y cada mes","PSG–Lens","Hora fijada, pero la web del club aún no mostraba el botón de compra. Activa la alerta.",["1-11"]),
 ("Por confirmar","Zingaro, teatro con caballos","No lo he puesto en el plan: varias guías lo terminan el 31 de diciembre y solo algunas agendas muestran pases en 2027.",["6-79"]),
 ("Vigilar reventa oficial","Sin entradas el 23 de diciembre","Para Francia–España, prueba antes el enlace del correo de venta que recibiste. No pagues en webs no oficiales.",["1-27","6-23","6-22"]),
 ("Ya: en venta","Junio con acento latino","Morat el 16 de junio, Don Omar el 25 y Karol G el 1 de julio, al lado de casa. Comprueba si quedan entradas.",["x-33","x-03","x-04"]),
 ("Ya: en venta","Grandes conciertos","Compra solo si el fin de semana te sirve.",["6-45","6-43","6-x08"]),
 ("Cuando elijas semana","Nieve y trenes","Los TGV están a la venta hasta el 2 de julio. Cierra primero la semana de esquí y después PSG–Lens. Francia–Escocia es la excepción: la venta es dudosa y manda la entrada.",["7-66","1-08"]),
 ("Enero","Lo que se anuncia","Recorrido del desfile lunar, programa de Banlieues Bleues, decreto de las presidenciales y, según una web especializada, apertura de los Intercités el 27. También se abren las reservas de la exposición de Billie Holiday.",["6-17","4-01","6-67","7-53"]),
 ("Ya","Holanda y Loira","Eurostar y hotel para el desfile de flores; alojamiento para el puente de la Ascensión.",["x-20","7-25","7-24","7-14"]),
 ("Antes de finales de marzo","Sorteo de Roland-Garros","La inscripción cerró el 17 de diciembre y la tuya está hecha. Si te toca, avisan por correo: revisa también el spam.",["2-05"]),
 ("Unos días antes","Louvre gratis, primer viernes","Las franjas del 5 de marzo, 2 de abril y 7 de mayo salen pocos días antes en ticket.louvre.fr. El museo no deja claro si son obligatorias: resérvala y evitas la duda.",["3-69","3-70","3-71"]),
 ("Unas dos semanas antes","Domingos gratis","Versalles, Orsay y la Orangerie piden franja reservada aunque la entrada sea gratis.",["3-68","3-65","3-66"]),
 ("Desde el 15 de marzo","Hanami de Sceaux","En 2026 la reserva gratuita se abrió ese día. Mira la web del parque.",["4-13"]),
 ("Hasta el 16 de marzo","Reventa oficial del Saut Hermès","La taquilla está agotada; la reventa oficial es la única vía segura.",["2-53"]),
 ("30 de marzo, 10:00","Roland-Garros: Opening Week","Por orden de llegada, máximo 15 entradas. El 31 es solo para titulares de tarifas reservadas.",["2-02","2-03","2-04"]),
 ("Unas tres semanas antes","Fútbol y rugby de liga","Espera a que la liga fije día y hora. En PSG usa Ticketplace; en Stade Français, su reventa oficial.",["1-16","1-22","1-30","1-41"]),
 ("Mediados de marzo","Vaux-le-Vicomte","El castillo anuncia entonces fechas y venta de 2027.",["7-04"]),
 ("Abril","Jardines y aviones","Giverny y La Ferté-Alais no han publicado su calendario de 2027.",["7-01","7-12"]),
]
SNOW = [
 dict(name="Les Sept Laux", week="21–28 de febrero", uid="x-31", way="TGV a Grenoble, unas 3 h, y autobús de una hora a Prapoutel (10–12 € por trayecto)", trip="200–400 €", pas="450 €", bed="400–900 € un estudio; una agencia pedía 1.608 €", total="1.050–2.450 €", seen="hasta 1.750 € con un estudio de particular, a precios sin fecha; desde 2.250 € con el único estudio con fecha que vi", clases="5 días lectivos, en principio: París vuelve a clase el lunes 22", miss="Francia–Escocia y Salsa Atelier. El circo y Billie Holiday caben en otras fechas."),
 dict(name="Sierra Nevada", week="21–28 de febrero", uid="x-32", way="Vuelo a Málaga, unas 2 h 30, y autobús por Granada", trip="250–500 €", pas="620–830 €, a precio de día suelto", bed="600–1.000 € un estudio", total="1.470–2.330 €", clases="5 días lectivos, igual que en Les Sept Laux", miss="Lo mismo que con Les Sept Laux."),
 dict(name="Andorra", week="14–21 de febrero", uid="x-30", way="Tren a Toulouse y autobús, unas 9 h puerta a puerta", trip="350–550 €", pas="725–800 €, según la fecha", bed="825–1.000 € un estudio", total="1.900–2.350 €", clases="Ninguno si el centro sigue el calendario escolar de París: vacaciones del 6 al 22 de febrero", miss="Meeting de atletismo, desfile lunar y el fin de semana de ballet. Sales al día siguiente de aterrizar."),
]
# Rough cost for two in euros with the cheapest seats, from the weekend budgets; f01-f03 depend on the ski week.
COST = {"f01":{"a":0,"b":50},"f02":{"a":0,"b":140},"f03":{"a":235,"b":90},"f04":45,"f05":155,"f06":130,"f07":120,"f08":20,"f09":200,
 "f10":600,"f11":260,"f12":170,"f13":320,"f14":195,"f15":{"a":110,"b":140},"f16":145}
# Optional extras for two, on top of either level.
EXTRA = {"f03":{"a":40,"b":0},"f05":10,"f06":50,"f07":90,"f13":170,"f15":110}
# Extra for two if every seat with a published range is mid-price instead of the cheapest; f03 adds a 60 EUR cushion for Lens.
MID = {"f01":{"a":0,"b":20},"f02":{"a":0,"b":170},"f03":{"a":110,"b":60},"f05":100,"f06":105,"f07":110,"f09":65,"f10":200,"f12":50,"f13":75,"f14":205,"f15":15}
SNOWTIP = "Primero, las clases de tu pareja. Si tiene vacaciones del 6 al 22 de febrero y no puede faltar después, elige la semana del 14 al 21. Si puede faltar del 22 al 26, mi recomendación es Les Sept Laux, del 21 al 28, con un estudio por menos de unos 1.300 €: es el viaje más corto y te deja una semana para instalarte. Por encima de ese precio, Andorra sale igual o mejor."
SNOWNOTE = """Los totales son para dos: 7 noches en estudio, 6 días de forfait y transporte. No incluyen material ni comidas.
Alojamiento en Les Sept Laux: los particulares piden de 400 a 550 €, sin fecha. El único precio que vi para el 20 de febrero, de una agencia, es de 1.608 €: con él, el viaje sube a unos 2.250–2.450 €, como Andorra o más.
Alojamiento en Andorra: vi dos estudios en Pas de la Casa a 826 y 847 € para esas semanas de febrero. En Sierra Nevada el alojamiento es estimación mía.
Forfaits: 225 € por persona en Les Sept Laux, según dos webs que no aclaran la temporada; de 362 a 396 € en Andorra, según otras dos.
Muchos apartamentos franceses se alquilan de sábado a sábado: mira también del 20 al 27, aunque pierdas la tarde de circo.
¿Y Les Sept Laux del 14 al 21? También se puede y evita faltar a clase, pero no tengo precios de alojamiento para esa semana: pídelos antes de descartarlo.
En las dos semanas hay vacaciones escolares en dos zonas de Francia, y en Málaga suele caer la Semana Blanca: habrá gente en las tres.
No elijas semana por Francia–Escocia: en diciembre no había entradas de venta general.
Antes de pagar, pide el calendario del centro de tu pareja. Las universidades no siempre siguen las vacaciones escolares, y puede haber exámenes."""
JUNE = [
 ("Suiza, del 19 al 26","Trenes de montaña ya abiertos y menos riesgo de nieve; el Tour de Suisse pasa por Andermatt el 19.",["7-49","7-46"]),
 ("Costa atlántica en coche","Puy du Fou de noche el viernes 18, y Burdeos el sábado 19 con una semifinal de rugby.",["7-45","1-62"]),
 ("Norte de Italia, desde el 12","Aida en la Arena de Verona desde 23 € y el lago de Garda al lado.",["7-50"]),
 ("Si te quedas unos días en París","Le Bourget del 18 al 20, Morat el 16, atletismo en Charléty y Don Omar el 25, y los grandes veleros de Rouen el fin de semana del 26 y 27.",["7-41","x-33","x-88","x-03","7-42"]),
]
WISH = [
 ("A vigilar: Maluma","Su gira de 2027 anuncia París, todavía sin fecha ni sala. Mira de vez en cuando su web oficial.",[],("Anuncio de la gira","https://www.ticketnews.com/2026/11/maluma-announces-60-date-world-tour-for-2027/"),None),
 ("América Latina en París","Las Semanas de América Latina y el Caribe suelen ir de finales de mayo a principios de junio. El programa sale poco antes.",["x-148"],None,"f16"),
 ("Francia en el Stade de France","Domingo 28 de marzo contra España, o 21 de febrero en rugby. Los dos están muy difíciles. Para España, prueba el correo de venta que recibiste; si no, reventa oficial.",["1-27","1-08"],None,"f07"),
 ("PSG","Lens tiene la hora fijada; Toulouse cierra la liga.",["1-11","1-60"],None,"f03"),
 ("Paris FC","El derbi contra el PSG es el partido del año.",["1-30"],None,"f08"),
 ("Rugby","Stade Français–Racing 92 en Jean-Bouin.",["1-41"],None,"f11"),
 ("Baloncesto","Nanterre 92 en la Plenitude Arena y la visita del Barcelona.",["2-34","2-29"],None,"f04"),
 ("Balonmano","Champions en Bercy el 3 de marzo y finales de Copa en mayo.",["2-40","2-47"],None,"f14"),
 ("Cirque d'Hiver Bouglione","Termina el 7 de marzo: es de lo primero que caduca. Les Folies Gruss, circo con caballos, sigue hasta el 28. Después queda Arbre, de los Bormann, miércoles, sábados y domingos.",["6-78","x-43","x-170"],None,"f03"),
 ("Philharmonie","La exposición de Billie Holiday abre reservas en enero. La Filarmónica Joven de Colombia y Flor de Toloache seguían a la venta el 23 de diciembre.",["6-17","6-x04","6-24"],None,"f15"),
 ("Louvre","Gratis los primeros viernes de mes, de 18:00 a 21:00.",["3-69","3-70"],None,"f04"),
 ("Jazz en la rue des Lombards","Duc des Lombards programa conciertos de lunes a sábado; las jams de viernes y sábado suelen ser de entrada libre. Confirma la agenda.",["6-x38"],("Ficha de Visit Paris Region","https://www.visitparisregion.com/fr/duc-des-lombards"),None),
 ("Juegos de mesa","Ludiverse en abril y noche semanal los miércoles.",["5-32","5-x04"],None,"f09"),
 ("Karts","RKC, junto al aeródromo de Pontoise, tiene cuatro circuitos y pide reserva. Alternativa bajo techo: el kart con realidad virtual de EVA en Montreuil.",["x-10","x-11"],None,None),
 ("Footgolf","Green Park, en Morangis. Una central de reservas da 20 € entre semana y 22 € en fin de semana; confirma antes.",["x-12"],None,"f12"),
 ("Probar golf","Lésigny-Réveillon: abierto todo el año; el campo de prácticas tiene luz.",["x-13"],None,None),
 ("Barco sin licencia","Marin d'Eau Douce, en La Villette: barco de cinco plazas desde 45 € la hora. Mejor desde abril.",["x-14"],None,None),
 ("La Tête dans les Nuages","No hace falta ir a Ópera: hay sala en el centro comercial Les 4 Temps, en La Défense.",["x-15"],None,None),
 ("Escape room en la calle","No encontré tarifa vigente de Street Escape. La oficina de turismo vende uno sobre arte urbano en la Butte-aux-Cailles.",["x-16"],None,None),
 ("Realidad virtual","Eclipso en Montparnasse, con expediciones que van rotando.",["3-45"],None,None),
 ("Parc Astérix","Abre el 27 de marzo. Evita los puentes: mejor un viernes o lunes de abril.",["7-10"],None,None),
 ("Disneyland","Cumple 35 años desde el 12 de abril. Ve entre semana, después del puente de la Ascensión.",["7-11"],None,"f13"),
 ("Outlets","La ropa de temporada baja de verdad en rebajas: del 23 de junio al 20 de julio de 2027, según France.fr.",[],("Fechas en France.fr","https://www.france.fr/fr/evenement/dates-soldes-ete/"),None),
 ("Puy du Fou","La Cinéscénie nocturna empieza el 5 de junio: encaja en vacaciones.",["7-45"],None,"junio"),
]
PRACT = ["x-217","x-20","x-21","x-22","7-53","7-54","7-55","7-56","7-57","7-58","7-59","7-60","7-61","7-62","7-63","7-64","7-65","7-66","7-67","7-x01","7-x02","3-75","3-76","6-13","6-14"]
