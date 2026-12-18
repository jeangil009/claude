#!/usr/bin/env python3
"""Genera specs.json: 50 reels de @obraenclaro (5 formatos x 10).

Todas las cifras de los reels "costo" y las respuestas de los "error" se calculan
y verifican aquí (assert) para que nada salga con una cuenta mal hecha.
Los precios y cláusulas son de EJEMPLO y así se rotulan en pantalla y en el caption.
"""
import json
from decimal import Decimal as Dn
from pathlib import Path

HASH = "#obraenclaro #IAparaingenieros #vidadeingeniero #construccion #ingenieriacivil"

# Tiempos por formato (segundos). cuts = whoosh, dings = remate para el módulo de música.
FMT = {
    "chat":   dict(dur=9,  t=dict(bub=[1.8, 3.3, 4.8], punch=6.0, end=6.8),
                   cuts=[1.8, 3.3, 4.8], dings=[6.0], end=6.8),
    "costo":  dict(dur=9,  t=dict(rows=[1.7, 2.5, 3.3], cnt0=4.0, cnt1=5.9, tag=6.2),
                   cuts=[1.7, 4.0], dings=[5.9], end=6.2),
    "error":  dict(dur=9,  t=dict(doc=[0.5, 0.8, 1.1, 1.4], cd=2.2, reveal=5.0, end=6.9),
                   cuts=[2.2, 5.0], dings=[5.1], end=6.9),
    "prompt": dict(dur=12, t=dict(doc=2.0, chat=4.4, typeEnd=7.2, resp=[7.6, 8.2, 8.8], hl=9.2, end=9.7),
                   cuts=[2.0, 4.4, 7.6], dings=[9.2], end=9.7),
    "lista":  dict(dur=9,  t=dict(items=[1.9, 3.5, 5.1], end=6.5),
                   cuts=[1.9, 3.5, 5.1], dings=[5.5], end=6.5),
}

reels = []

# ------------------------------------------------------------------ CHAT (humor / POV)
chat = [
 ("El cliente: «es un cambio pequeñito»", "POV: el cliente dice *«es un cambio pequeñito»*",
  [("l","cliente","Solo hay que mover una pared"),("r","residente","¿La de carga?"),("l","cliente","Esa misma")],
  "PEQUEÑITO = +3 SEMANAS"),
 ("El proveedor: «llega mañana»", "El proveedor: *«llega mañana»*",
  [("r","residente","¿Mañana mañana?"),("l","proveedor","Mañana... de alguna semana"),("r","residente","Anoto: llega mañana")],
  "MAÑANA NO ES UNA FECHA"),
 ("El inspector un viernes a las 4 pm", "El inspector, *viernes 4 pm*",
  [("l","inspector","Solo una observación rápida"),("r","residente","¿Cuántas?"),("l","inspector","34. Chiquitas.")],
  "RÁPIDA = 34 OBSERVACIONES"),
 ("La lluvia el día del vaciado", "Día del vaciado. Pronóstico: *10% de lluvia*",
  [("r","residente","Solo 10% de lluvia hoy"),("l","mixer","Estoy llegando"),("l","cielo","Yo también")],
  "10% = TODO EL VACIADO"),
 ("El RFI que nadie responde", "El RFI que nadie *responde*",
  [("r","residente","Día 1: RFI enviado"),("l","oficina","Día 22: «ver plano»"),("r","residente","El plano que causó la duda")],
  "RESPUESTA: «VER PLANO»"),
 ("El cronograma: reunión vs obra", "El cronograma: *reunión vs obra*",
  [("l","reunión","Todo en ruta, ing."),("r","obra","Falta el permiso y el acero"),("l","reunión","Eso es un detalle")],
  "REUNIÓN: 100% · OBRA: 38%"),
 ("El plano dice una cosa, la obra otra", "El plano dice una cosa. La obra, *otra*",
  [("l","arquitecto","Eso está en el plano"),("r","residente","¿Cuál versión?"),("l","arquitecto","La última")],
  "PLANO_FINAL_FINAL_3.PDF"),
 ("La cuenta de avance que nunca se paga", "La cuenta de avance que *nunca se paga*",
  [("r","contratista","Cuenta de avance enviada"),("l","cliente","Recibida. En revisión."),("l","cliente","(90 días después) En revisión.")],
  "EN REVISIÓN... DESDE ENERO"),
 ("El maestro de obra: «así se hace de toda la vida»", "El maestro: *«así se hace de toda la vida»*",
  [("r","residente","El detalle dice otra cosa"),("l","maestro","Ing., así se hace de toda la vida"),("r","residente","Y el inspector llega a las 3")],
  "LA VIDA NO ES UNA ESPECIFICACIÓN"),
 ("La IA y el plano del arquitecto", "Yo pidiéndole a la *IA* que entienda el plano",
  [("r","tú","IA, ¿qué dice este plano?"),("l","IA","Necesito más contexto"),("r","tú","Yo también")],
  "LA IA TAMBIÉN PIDIÓ UN RFI"),
]
for i, (name, pov, msgs, punch) in enumerate(chat, 1):
    cap = (f"{name}. Situación genérica de obra, para reír y compartir.\n\n"
           "Etiqueta al colega que vivió esto 👇\n\n#vidadeingeniero #obraenclaro #residentedeobra #ingenieriacivil #construccion")
    reels.append(dict(id=f"h{i:02d}", fmt="chat", topic=name,
        spec=dict(pov=pov, chat=[dict(side=s, who=w, t=t) for s, w, t in msgs], punch=punch),
        caption=cap))

# ------------------------------------------------------------------ COSTO (cifras calculadas)
def money(x, dec=0):
    s = f"{Dn(x):,.{dec}f}"
    return s

costo = []
def add_costo(hook, sub, rows, total, tag, clabel, topic, q):
    costo.append((hook, sub, rows, total, tag, clabel, topic, q))

# c01 concreto de más por números invertidos
good = Dn("9.0") * Dn("6.0") * Dn("0.12"); bad = Dn("9.0") * Dn("6.0") * Dn("0.21")
extra = bad - good; assert good == Dn("6.480") and bad == Dn("11.340") and extra == Dn("4.860")
tot = extra * 150; assert tot == Dn("729.000")
add_costo("UNOS NÚMEROS INVERTIDOS", "Losa de ejemplo 9.0 × 6.0 m, espesor 0.12 m.",
  [dict(l="Pedido correcto", v="6.48 m³"), dict(l="Pedido con 0.21", v="11.34 m³", bad=True), dict(l="Sobra 4.86 m³ × US$ 150", v="")],
  int(tot), "MIDE DOS VECES. PIDE UNA.", "CONCRETO QUE SOBRA", "Espesor invertido en un pedido de concreto",
  "¿Cuál fue el error de números más caro que viste en obra?")
# c02 desperdicio de acero
kg = Dn(8000); plan = kg * Dn("0.05"); real = kg * Dn("0.12"); ex = real - plan
assert plan == 400 and real == 960 and ex == 560
tot = ex * Dn("1.20"); assert tot == Dn("672.00")
add_costo("7 PUNTOS DE DESPERDICIO", "Acero de ejemplo: 8,000 kg. US$ 1.20 por kg.",
  [dict(l="Plan: 5% desperdicio", v="400 kg"), dict(l="Real: 12% desperdicio", v="960 kg", bad=True), dict(l="Extra 560 kg × US$ 1.20", v="")],
  int(tot), "CORTA CON PLAN, NO A OJO.", "ACERO QUE SE VA", "Desperdicio de acero: plan 5% vs real 12%",
  "¿Cuánto desperdicio de acero es normal en tus obras?")
# c03 multa por atraso (cláusula de ejemplo)
dia = Dn(400000) * Dn("0.001"); assert dia == Dn("400.000")
tot = dia * 15; assert tot == Dn("6000.000")
add_costo("15 DÍAS DE ATRASO", "Cláusula de EJEMPLO. Tu contrato manda.",
  [dict(l="Contrato de ejemplo", v="US$ 400,000"), dict(l="Multa ejemplo 0.1% / día", v="US$ 400"), dict(l="Atraso", v="15 días", bad=True)],
  int(tot), "EL CRONOGRAMA TAMBIÉN SE CUIDA.", "MULTA DE EJEMPLO", "Multa diaria por atraso (cláusula de ejemplo)",
  "¿Cómo llevas el control de plazos en tus contratos?")
# c04 cuadrilla parada
dia = Dn(6) * 8 * Dn("4.50"); assert dia == Dn("216.00")
tot = dia * 5; assert tot == Dn("1080.00")
add_costo("LA CUADRILLA ESPERANDO MATERIAL", "Cuadrilla de ejemplo: 6 personas, 8 h.",
  [dict(l="6 × 8 h × US$ 4.50", v="US$ 216 / día"), dict(l="El material no llegó", v="5 días", bad=True), dict(l="216 × 5 días", v="")],
  int(tot), "PEDIR A TIEMPO TAMBIÉN ES COSTO.", "MANO DE OBRA PARADA", "Cuadrilla parada por falta de material",
  "¿Qué material te ha frenado más veces la obra?")
# c05 equipo parado
dia = Dn(65) * 8; assert dia == 520
tot = dia * 4; assert tot == 2080
add_costo("LA MÁQUINA PARADA SIGUE COBRANDO", "Retroexcavadora de ejemplo: US$ 65/h.",
  [dict(l="US$ 65 × 8 h", v="US$ 520 / día"), dict(l="Días de lluvia", v="4 días", bad=True), dict(l="520 × 4 días", v="")],
  int(tot), "REVISA EL CONTRATO DE ALQUILER.", "ALQUILER SIN TRABAJAR", "Equipo alquilado parado por lluvia",
  "¿Cómo manejas el alquiler de equipo en temporada de lluvia?")
# c06 retrabajo repello
tot = Dn(120) * Dn("6.50"); assert tot == Dn("780.00")
add_costo("REPELLO MAL ESCUADRADO", "Costo de ejemplo: US$ 6.50 por m² rehecho.",
  [dict(l="Área a rehacer", v="120 m²", bad=True), dict(l="Costo rehacer", v="US$ 6.50 / m²"), dict(l="120 × 6.50", v="")],
  int(tot), "SE PAGA DOS VECES.", "RETRABAJO", "Retrabajo por repello mal escuadrado",
  "¿Cuál es el retrabajo más común que ves en acabados?")
# c07 cotización mal comparada
a = Dn(4850) + Dn(420); b = Dn(5100); assert a == 5270 and a - b == 170
add_costo("LA MÁS BARATA NO ERA LA MÁS BARATA", "Dos cotizaciones de ejemplo.",
  [dict(l="A: 4,850 + flete 420", v="US$ 5,270", bad=True), dict(l="B: todo incluido", v="US$ 5,100"), dict(l="5,270 − 5,100", v="")],
  int(a - b), "COMPARA EL TOTAL, NO EL PRECIO.", "AHORRO REAL", "Cotización A (sin flete) vs B (todo incluido)",
  "¿Qué es lo que más se olvida al comparar cotizaciones?")
# c08 avance inflado
decl = Dn(250000) * Dn("0.40"); med = Dn(250000) * Dn("0.32"); dif = decl - med
assert decl == 100000 and med == 80000 and dif == 20000
add_costo("8 PUNTOS DE AVANCE QUE NO EXISTEN", "Contrato de ejemplo: US$ 250,000.",
  [dict(l="Declarado: 40%", v="US$ 100,000", bad=True), dict(l="Medido en obra: 32%", v="US$ 80,000"), dict(l="Diferencia: 8 puntos", v="")],
  int(dif), "MIDE ANTES DE COBRAR.", "COBRO SIN RESPALDO", "Avance declarado 40% vs medido 32%",
  "¿Cómo verificas el avance antes de firmar una cuenta?")
# c09 extra sin orden escrita
tot = Dn(35) * 48; assert tot == 1680
add_costo("TRABAJO EXTRA SIN ORDEN ESCRITA", "Adicional de ejemplo: 35 m² a US$ 48.",
  [dict(l="Adicional ejecutado", v="35 m²"), dict(l="Precio de ejemplo", v="US$ 48 / m²"), dict(l="Orden escrita", v="NO HAY", bad=True)],
  int(tot), "SIN PAPEL, NO HAY EXTRA.", "SE QUEDA SIN COBRAR", "Trabajo adicional sin orden escrita",
  "¿Alguna vez hiciste un extra «de palabra»?")
# c10 mixers esperando
h = Dn(4) * Dn("1.5"); assert h == 6
tot = h * 40; assert tot == 240
add_costo("EL VACIADO QUE ARRANCÓ TARDE", "Camiones de ejemplo: US$ 40 por hora.",
  [dict(l="4 camiones × 1.5 h", v="6 h", bad=True), dict(l="Tarifa de espera", v="US$ 40 / h"), dict(l="6 h × 40", v="")],
  int(tot), "COORDINA ANTES DE VACIAR.", "COSTO DE ESPERAR", "Camiones de concreto esperando al inicio del vaciado",
  "¿Qué es lo que más retrasa tus vaciados?")

for i, (hook, sub, rows, total, tag, clabel, topic, q) in enumerate(costo, 1):
    # la última fila lleva el cálculo; el valor se completa con el total
    rows = [dict(r) for r in rows]
    if rows[-1]["v"] == "":
        rows[-1]["v"] = "= US$ " + money(total)
    cap = (f"{hook.capitalize() if False else hook[0] + hook[1:].lower()}. Cuenta de ejemplo: US$ {money(total)}.\n\n"
           f"{q}\n\nCifras y precios de ejemplo; usa los de tu contrato.\n\n"
           "#obraenclaro #IAparaingenieros #vidadeingeniero #construccion #presupuestos")
    reels.append(dict(id=f"c{i:02d}", fmt="costo", topic=topic,
        spec=dict(hook=hook, sub=sub, rows=rows, total=total, unit="US$", dec=0, tag=tag, clabel=clabel),
        caption=cap))

# ------------------------------------------------------------------ ERROR (¿dónde está el error?)
assert Dn("20.00") + Dn("10.50") + Dn("5.00") == Dn("35.50")
assert Dn("0.576") * 8 == Dn("4.608") and Dn("0.576") * 10 == Dn("5.760")
assert Dn("1.20") * Dn("1.20") * Dn("0.40") == Dn("0.5760")
assert 30000 - 3000 == 27000 and 120000 * 0.25 == 30000
assert Dn("0.30") * Dn("0.50") * Dn("6.00") == Dn("0.9000")
assert Dn("2.50") - Dn("0.20") == Dn("2.30") and Dn("10") * Dn("0.02") == Dn("0.20")
assert 50 * 20 + 30 * 15 + 80 * 5 == 1850
assert 10 * 18 == 180 and Dn(180) / 120 == Dn("1.5")
assert Dn("4.5") * 100 == 450
assert Dn(40) / 16 == Dn("2.5")
err = [
 ("CUADRO DE ÁREAS", ["Sala 4.00 × 5.00 = 20.00 m²","Cocina 3.00 × 3.50 = 10.50 m²","Baño 2.00 × 2.50 = 5.00 m²","Total = 36.50 m²"], 3,
  "20 + 10.5 + 5 = *35.50 m²*. Un décimo mal sumado y el piso sale corto.", "Cuadro de áreas con suma incorrecta"),
 ("CONCRETO · ZAPATAS", ["Zapata 1.20 × 1.20 × 0.40","Una zapata = 0.576 m³","8 zapatas = 5.76 m³","Pedir +5% = 6.05 m³"], 2,
  "8 × 0.576 = *4.608 m³*, no 5.76. Estabas pidiendo para 10 zapatas.", "Volumen de 8 zapatas mal multiplicado"),
 ("CRONOGRAMA", ["Excavación: días 1 al 5","Cimientos: días 6 al 12","Columnas: días 10 al 19","Losa: días 20 al 27"], 2,
  "Columnas desde el día 10; cimientos hasta el *día 12*. Lógica rota.", "Dependencia rota en un cronograma"),
 ("CUENTA DE AVANCE", ["Contrato: US$ 120,000","Avance 25% = US$ 30,000","Retención 10% = US$ 3,000","A pagar = US$ 30,000"], 3,
  "30,000 − 3,000 = *US$ 27,000*. La retención no se la lleva el viento.", "A pagar sin descontar la retención"),
 ("VIGA · CONCRETO", ["Viga 0.30 × 0.50 m","Largo 6.00 m","Vol = 0.30 × 0.50 × 6.00","Vol = 9.00 m³"], 3,
  "0.30 × 0.50 × 6.00 = *0.90 m³*. Un cero de más son 10 veces el concreto.", "Volumen de viga con un cero de más"),
 ("DESAGÜE", ["Longitud: 10.00 m","Pendiente: 2%","Desnivel = 10 × 0.02 = 0.20 m","Cota 2.50 inicial, 2.70 final"], 3,
  "El desagüe debe *bajar*: 2.50 − 0.20 = 2.30. Con 2.70 el agua sube.", "Cota final de un desagüe que sube"),
 ("PRESUPUESTO (US$)", ["Muro 50 m² × 20 = 1,000","Piso 30 m² × 15 = 450","Pintura 80 m² × 5 = 400","Subtotal = 1,950"], 3,
  "1,000 + 450 + 400 = *1,850*. Cien dólares que nadie pidió.", "Suma de presupuesto con 100 de más"),
 ("CARGA ELÉCTRICA", ["10 luminarias de 18 W","Total = 10 × 18 = 180 W","Tensión: 120 V","Corriente = 180 ÷ 120 = 15 A"], 3,
  "180 ÷ 120 = *1.5 A*. Un decimal movido y el breaker sale 10 veces mayor.", "Corriente con el decimal movido"),
 ("LECTURA DE PLANO", ["Escala del plano: 1:100","Medida en plano: 4.5 cm","Real = 4.5 × 100 = 450 cm","Real = 45 m"], 3,
  "450 cm = *4.5 m*, no 45 m. Dividir entre 100 se olvida.", "Conversión de escala mal hecha"),
 ("RENDIMIENTO", ["Muro total: 40 m²","Una cuadrilla: 8 m² por día","Con 1 cuadrilla: 5 días","Con 2 cuadrillas: 10 días"], 3,
  "Con dos cuadrillas el tiempo baja a *2.5 días*; no se duplica.", "Rendimiento de cuadrillas mal razonado"),
]
for i, (title, lines, ans, expl, topic) in enumerate(err, 1):
    letra = "ABCD"[ans]
    cap = (f"¿Dónde está el error? Documento de ejemplo: {title.capitalize()}.\n\n"
           f"Comenta la letra (A, B, C o D) antes de que termine el reel 👇\n\n"
           "La respuesta está al final del video.\n\n"
           "Documento de ejemplo.\n\n#obraenclaro #IAparaingenieros #vidadeingeniero #construccion #ingenieriacivil")
    reels.append(dict(id=f"e{i:02d}", fmt="error", topic=topic,
        spec=dict(title=title, lines=lines, answer=ans, expl=expl), caption=cap))

# ------------------------------------------------------------------ PROMPT (IA como protagonista)
P = [
 dict(topic="Revisar un pliego: plazos y penalidades",
  hook="ESTE PROMPT REVISA UN PLIEGO EN 30 SEGUNDOS", doctitle="PLIEGO",
  doc=["Plazo: 120 días calendario.","Aviso de atraso: dentro de 3 días.","Penalidad: 0.5% por día de atraso.","Entrega parcial: sin pago adelantado.","Discrepancias: prevalece el pliego."],
  prompt="Lee este pliego y dime: plazos de aviso, penalidades y cláusulas que me pongan en riesgo. Responde en lista corta.",
  resp=["Aviso de atraso: solo *3 días*","Multa 0.5% diaria, sin tope","Sin pago adelantado en parciales"], hl=0,
  full="Actúa como ingeniero de contratos. Voy a pegar un pliego.\nDime:\n1) Plazos de aviso y notificación.\n2) Penalidades y cómo se calculan.\n3) Cláusulas que me pongan en riesgo.\nResponde en lista corta y cita el texto de cada punto. No inventes datos.",
  q="¿Qué documento quieres que revisemos con IA?"),
 dict(topic="Cronograma con lógica rota",
  hook="LA IA ENCUENTRA ERRORES EN TU CRONOGRAMA", doctitle="CRONOGRAMA",
  doc=["Act.1 Excavación · 5 d · inicio 1","Act.2 Cimientos · 7 d · inicio 4","Act.3 Columnas · 10 d · inicio 11","Act.4 Losa · 8 d · inicio 19","Holgura total: 0 días en todas"],
  prompt="Revisa este cronograma: dependencias rotas, actividades sin holgura y fechas que no cuadran. Dame los 3 riesgos mayores.",
  resp=["Cimientos (día 4) pisan la excavación","Losa (día 19) pisa las columnas","Holgura 0: cualquier atraso pesa"], hl=0,
  full="Actúa como planificador de obra. Te paso un cronograma con actividades, duraciones y fechas de inicio.\nRevisa:\n1) Dependencias rotas (una actividad empieza antes de que termine su predecesora).\n2) Actividades sin holgura.\n3) Fechas que no cuadran con la duración.\nDame los 3 riesgos mayores y cómo corregirlos. Si falta un dato, pregúntalo.",
  q="¿Quieres que revisemos un cronograma completo?"),
 dict(topic="Cuenta de avance vs cantidades medidas",
  hook="ESTE PROMPT CAZA COBROS SIN RESPALDO", doctitle="CUENTA DE AVANCE",
  doc=["Muro de bloque · contrato 200 m²","Cobrado acumulado: 180 m²","Medido en obra: 150 m²","Repello · contrato 400 m²","Cobrado: 0 m² · Medido: 60 m²"],
  prompt="Compara lo cobrado con lo medido por partida y marca las partidas que cobran más de lo ejecutado. Tabla breve.",
  resp=["Muro: cobrado 180, medido 150","Exceso: *30 m²* sin respaldo","Repello: ejecutado y sin cobrar"], hl=1,
  full="Actúa como ingeniero de costos. Te paso una cuenta de avance y las cantidades medidas en obra, por partida.\nHaz una tabla breve con: partida, contratado, cobrado, medido y diferencia.\nMarca las partidas donde lo cobrado supera lo medido y las que están ejecutadas pero sin cobrar.\nNo supongas cantidades: si falta una, dilo.",
  q="¿Con qué cuenta de avance quieres probarlo?"),
 dict(topic="Notificación escrita de un evento",
  hook="UNA NOTIFICACIÓN FORMAL EN 1 MINUTO", doctitle="NOTAS DEL DÍA",
  doc=["Hoy 10:30: lluvia fuerte en sitio.","Se suspendió el vaciado de losa.","Cuadrilla de 8 personas en espera.","Camiones de concreto ya en ruta.","Sin acta firmada por inspección."],
  prompt="Redacta una notificación formal breve: hecho, fecha, impacto en plazo y costo, y lo que solicito. Tono neutro y claro.",
  resp=["Asunto: suspensión por lluvia","Impacto: vaciado y 8 personas","*Solicito*: reconocer el tiempo perdido"], hl=2,
  full="Actúa como ingeniero residente. Con estas notas del día, redacta una notificación formal breve con:\n1) Hecho y fecha.\n2) Impacto en plazo y en costo.\n3) Lo que solicito.\nTono neutro, claro y sin culpar a nadie. No cites artículos de ley ni inventes cifras: usa solo lo que dicen las notas.",
  q="¿Qué evento te gustaría notificar mejor?"),
 dict(topic="Resumen de acta con responsables y fechas",
  hook="DE UN ACTA CONFUSA A UNA TABLA CLARA", doctitle="ACTA DE REUNIÓN",
  doc=["Se acordó revisar el drenaje.","Pedro enviará la cotización el viernes.","Falta definir quién aprueba el cambio.","Cliente confirma visita el martes.","Se pospone el vaciado hasta nuevo aviso."],
  prompt="Resume esta acta en una tabla: decisión, responsable y fecha. Marca lo que quedó sin responsable.",
  resp=["Cotización: Pedro · viernes","Visita del cliente: martes","*Sin responsable*: aprobar el cambio"], hl=2,
  full="Actúa como secretario técnico de obra. Te paso el texto de un acta de reunión.\nArma una tabla con: decisión, responsable y fecha.\nAl final lista lo que quedó sin responsable o sin fecha, y propón una pregunta para cerrar cada pendiente.\nNo inventes responsables ni fechas.",
  q="¿Qué acta quieres convertir en tabla?"),
 dict(topic="Comparar dos cotizaciones",
  hook="COMPARA DOS COTIZACIONES SIN ERRORES", doctitle="COTIZACIONES",
  doc=["A: US$ 4,850 · sin flete","B: US$ 5,100 · flete incluido","A: entrega en 15 días","B: entrega en 5 días","A: precio válido por 7 días"],
  prompt="Compara estas dos cotizaciones en costo total, plazo y condiciones. Dime cuál conviene y qué falta preguntar.",
  resp=["*A no incluye flete*: falta su costo","B entrega 10 días antes","Pregunta: ¿hasta cuándo vale B?"], hl=0,
  full="Actúa como comprador técnico de obra. Te paso dos cotizaciones del mismo material.\nCompáralas en: costo total (incluye flete, impuestos y condiciones), plazo de entrega, validez del precio y garantías.\nDime cuál conviene y qué datos faltan preguntar a cada proveedor. No supongas lo que no esté escrito.",
  q="¿Qué cotización quieres comparar?"),
 dict(topic="Especificación técnica contra plano",
  hook="LA IA CRUZA ESPECIFICACIÓN Y PLANO", doctitle="ESPEC. VS PLANO",
  doc=["Espec.: concreto f'c = 280 kg/cm²","Plano: losa con f'c = 210 kg/cm²","Espec.: recubrimiento 4 cm","Plano: recubrimiento 2.5 cm","Espec.: acero grado 60"],
  prompt="Compara la especificación con el plano y lista las contradicciones con su impacto. Una línea por contradicción.",
  resp=["Concreto: *280 vs 210* kg/cm²","Recubrimiento: 4 cm vs 2.5 cm","Acero: el plano no lo indica"], hl=0,
  full="Actúa como revisor de proyectos. Te paso un fragmento de la especificación técnica y el cuadro de datos del plano.\nCompáralos y lista las contradicciones: qué dice cada documento, cuál es el impacto y qué RFI sugieres enviar.\nUna línea por contradicción. No asumas cuál documento prevalece: indícalo como pregunta.",
  q="¿Qué especificación quieres cruzar con su plano?"),
 dict(topic="Checklist de cierre de contrato",
  hook="UN CHECKLIST DE CIERRE EN 20 SEGUNDOS", doctitle="CIERRE DE OBRA",
  doc=["Obra terminada al 100%.","Pendientes (punch list): 14 ítems.","Manuales de equipos: sin entregar.","Planos as-built: en revisión.","Garantías: sin firmar."],
  prompt="Arma un checklist de cierre de contrato con lo que falta, quién lo entrega y qué puede retrasar el pago final.",
  resp=["Falta: manuales y garantías","En revisión: planos as-built","*14 pendientes* por cerrar"], hl=2,
  full="Actúa como gerente de proyecto en el cierre de un contrato de obra. Con este estado de documentos, arma un checklist con: lo que falta, quién lo entrega, fecha límite sugerida y qué puede retrasar el pago final.\nUsa solo lo que dice el estado; si falta información, pregunta.",
  q="¿Qué te falta para cerrar tu próximo contrato?"),
 dict(topic="Bitácora a informe diario",
  hook="DE NOTAS SUELTAS A INFORME DIARIO", doctitle="NOTAS DE BITÁCORA",
  doc=["7:00 llegó la cuadrilla (8).","9:30 llegó concreto, 6 m³.","11:00 falla de bomba, 40 min.","14:00 llovizna, se cubrió.","16:30 vaciado terminado."],
  prompt="Convierte estas notas en un informe diario: personal, actividades, incidentes y pendientes. Máximo 6 líneas.",
  resp=["Personal: 8 · Concreto: 6 m³","*Incidente*: falla de bomba 40 min","Cierre: vaciado terminado 16:30"], hl=1,
  full="Actúa como residente de obra. Convierte estas notas de bitácora en un informe diario con: personal, actividades ejecutadas, incidentes y pendientes.\nMáximo 6 líneas, en orden cronológico y con las horas tal como aparecen. No agregues datos que no estén en las notas.",
  q="¿Quieres probarlo con tus notas del día?"),
 dict(topic="Contradicciones entre adenda y pliego",
  hook="LA ADENDA CONTRADICE AL PLIEGO", doctitle="PLIEGO Y ADENDA",
  doc=["Pliego: entrega en 90 días.","Adenda 2: entrega en 75 días.","Pliego: garantía de 12 meses.","Adenda 2: no menciona garantía.","Anexo: visita técnica obligatoria."],
  prompt="Compara el pliego y la adenda y lista lo que cambió o se contradice. Dime qué dice el documento sobre cuál prevalece.",
  resp=["Plazo: *90 vs 75 días*","Garantía: la adenda no la menciona","Pregunta: ¿cuál plazo manda?"], hl=0,
  full="Actúa como revisor de pliegos. Te paso el texto del pliego y de una adenda.\nCompáralos y lista: 1) lo que cambió, 2) lo que se contradice, 3) lo que la adenda no menciona.\nSi el documento dice cuál prevalece, cítalo textual; si no lo dice, plantea la pregunta para enviar como consulta. No cites leyes ni inventes cláusulas.",
  q="¿Qué adenda te dio más dolores de cabeza?"),
]
for i, p in enumerate(P, 1):
    assert len(p["prompt"]) <= 140, (i, len(p["prompt"]))
    assert len(p["doc"]) == 5 and all(len(x) <= 40 for x in p["doc"]), (i, p["doc"])
    cap = (f"{p['hook'][0] + p['hook'][1:].lower()}.\n\nPrompt para copiar:\n{p['full']}\n\n"
           f"La IA ayuda a revisar; la decisión es tuya.\n\n{p['q']}\n\nDocumento de ejemplo.\n\n"
           "#obraenclaro #IAparaingenieros #vidadeingeniero #construccion #ingenieriacivil")
    reels.append(dict(id=f"p{i:02d}", fmt="prompt", topic=p["topic"],
        spec=dict(hook=p["hook"], doctitle=p["doctitle"], doc=p["doc"], prompt=p["prompt"], resp=p["resp"], hl=p["hl"]),
        caption=cap))

# ------------------------------------------------------------------ LISTA (guardable)
L = [
 ("3 FRASES QUE NUNCA ACEPTES POR WHATSAPP", [("«Hazlo así, luego lo formalizamos»","Pide la orden por escrito"),("«Es un ajuste menor»","Menor para quién: pide el costo"),("«Eso ya estaba incluido»","Pide la cláusula, no la opinión")], "Órdenes verbales"),
 ("3 DATOS QUE TODA ACTA DEBE TENER", [("Qué se decidió","Una frase, sin ambigüedad"),("Quién responde","Un nombre, no «el equipo»"),("Para cuándo","Fecha exacta, no «pronto»")], "Datos mínimos de un acta"),
 ("ANTES DE FIRMAR UNA CUENTA DE AVANCE", [("Cantidades medidas en sitio","No lo que dice el reporte"),("Retención aplicada","Que sea la del contrato"),("Partidas ya cobradas","Que no se repitan")], "Revisión de una cuenta de avance"),
 ("3 SEÑALES DE UN CRONOGRAMA IRREAL", [("Todo en cadena, sin holgura","Un atraso mueve todo"),("Sin permisos ni compras","Solo actividades de obra"),("Cuadrillas al 100% siempre","Nadie se enferma ni llueve")], "Señales de un cronograma irreal"),
 ("3 PREGUNTAS ANTES DE ACEPTAR UNA COTIZACIÓN", [("¿Incluye flete?","El transporte cambia el total"),("¿Hasta cuándo vale el precio?","Pide la fecha por escrito"),("¿Y si faltan unidades?","Plazo y reposición")], "Preguntas para cotizaciones"),
 ("3 FOTOS QUE SALVAN UNA OBRA", [("Lo que se va a tapar","Antes del repello o la losa"),("La misma toma cada semana","Mismo ángulo, mismo lugar"),("El incidente, con fecha","Clima, daños, interrupciones")], "Fotos de respaldo en obra"),
 ("3 ERRORES AL LEER UN PLANO", [("Medir con regla sobre el dibujo","Usa las cotas, no el papel"),("Olvidar la revisión","¿Es la última versión?"),("No cruzar con la especificación","Plano y texto deben coincidir")], "Errores al leer un plano"),
 ("3 DOCUMENTOS QUE RESPALDAN UN RECLAMO", [("Notificación por escrito","A tiempo y con fecha"),("Registro fotográfico","Antes, durante y después"),("Bitácora del día","Quién, qué y cuánto")], "Respaldo de un reclamo"),
 ("3 PROMPTS DE IA QUE UN RESIDENTE GUARDA", [("«Resume esta acta»","Con responsable y fecha"),("«Compara dos cotizaciones»","Costo total, plazo, condiciones"),("«Redacta esta notificación»","Hecho, impacto y solicitud")], "Prompts útiles para un residente"),
 ("3 COSAS QUE NO DELEGAS A LA IA", [("La decisión final","Tú firmas, tú respondes"),("Las cifras sin verificar","Contrástalas con plano y contrato"),("El criterio de obra","La IA no estuvo en el sitio")], "Lo que no se delega a la IA"),
]
for i, (hook, items, topic) in enumerate(L, 1):
    cap = (f"{hook[0] + hook[1:].lower()}.\n\n" +
           "\n".join(f"{n}. {t} — {s}" for n, (t, s) in enumerate(items, 1)) +
           "\n\nGuárdalo y mándaselo a tu residente.\n\n¿Cuál agregarías tú?\n\n"
           "#obraenclaro #IAparaingenieros #vidadeingeniero #construccion #ingenieriacivil")
    reels.append(dict(id=f"l{i:02d}", fmt="lista", topic=topic,
        spec=dict(hook=hook, items=[dict(t=t, s=s) for t, s in items]), caption=cap))

# ------------------------------------------------------------------ calendario: 3 por día, formatos mezclados
orden = ["chat", "error", "prompt", "costo", "lista"]
por_fmt = {f: [r for r in reels if r["fmt"] == f] for f in orden}
secuencia = []
k = 0
while any(por_fmt.values()):
    for f in orden[k % 5:] + orden[:k % 5]:
        if por_fmt[f]:
            secuencia.append(por_fmt[f].pop(0))
    k += 1
SLOTS = ["07:30", "12:30", "19:00"]
for n, r in enumerate(secuencia):
    r["day"] = n // 3 + 1
    r["slot"] = SLOTS[n % 3]
    r["order"] = n + 1
    r["dur"] = FMT[r["fmt"]]["dur"]
    r["t"] = FMT[r["fmt"]]["t"]
    r["spec"]["fmt"] = r["fmt"]
    r["spec"]["t"] = FMT[r["fmt"]]["t"]
    if r["fmt"] == "prompt":
        r["spec"]["t"] = FMT["prompt"]["t"]
assert len(secuencia) == 50 and len({r["id"] for r in secuencia}) == 50

out = Path(__file__).resolve().parent.parent / "specs.json"
out.write_text(json.dumps(dict(fmt=FMT, reels=secuencia), ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", len(secuencia), "reels →", out)
for f in orden:
    print(f, sum(1 for r in secuencia if r["fmt"] == f))
