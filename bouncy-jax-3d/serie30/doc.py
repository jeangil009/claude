from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
C=[("El secreto del jardín","Bouncy tropieza con un huevo gigante de colores, escondido entre las flores.","El huevo se mueve solo. ¿Qué hay adentro?"),
("¡Está frío!","El huevo tiembla. Bouncy y Copito prueban abrigos divertidos hasta dar con uno que funciona.","Desde adentro suena un «toc, toc». ¿Quién toca?"),
("Toc, toc","Ellos tocan y el huevo contesta con el mismo ritmo. ¡Hacen música juntos!","El huevo se ilumina. ¿Por qué brilla?"),
("La luz azul","El huevo cambia de color según lo que siente: azul triste, amarillo feliz.","Amanece y el huevo no está. ¿Dónde se fue?"),
("¡Se escapó el huevo!","El huevo rueda por la colina y lo persiguen por todo el pueblo.","Cae al lago… ¿flota o se hunde?"),
("El huevo navegante","La nubecita ayuda a empujarlo hasta la orilla.","En la arena hay una huella enorme. ¿De quién es?"),
("La huella gigante","El detective Bouncy la mide: ¡caben los dos adentro!","Una sombra muy grande cruza el cielo. ¿Quién vuela?"),
("Una noche con el huevo","Se turnan para cuidarlo, pero los dos se duermen.","¡Crac! Aparece la primera grieta."),
("Crac, crac","Cada chiste que cuentan abre otra grieta: ¡el huevo se ríe!","Asoma una patita verde. ¿Qué animal será?"),
("¡Nació!","Nace Chispa, un dragoncito bebé que estornuda burbujas.","Mira a Bouncy y dice: «¿Mamá?»"),
("No soy tu mamá","Chispa sigue a Bouncy y lo imita en todo. Bouncy promete ayudarlo.","A Chispa le suena la panza. ¿Qué come un dragón?"),
("¿Qué come Chispa?","Prueba de todo y hace caras. Al final le encantan las fresas.","Come una fresa y… ¡empieza a crecer!"),
("¡Qué grande estás!","Crece hasta que no cabe por la puerta. Un estornudo lo devuelve a su tamaño.","El estornudo abrió una puerta en el árbol. ¿Adónde lleva?"),
("La puerta del árbol","Adentro hay un mapa antiguo con el dibujo de un dragón y una isla.","Al mapa le falta un pedazo. ¿Quién lo tiene?"),
("El pedazo perdido","Lo tiene un pajarito, como techo de su nido. Le hacen un techo mejor.","El mapa muestra tres pruebas. ¿Cuál es la primera?"),
("Las alas de Chispa","Chispa intenta volar y se cae de formas graciosas. Aprende a intentarlo otra vez.","¡Vuela! Pero no sabe bajar…"),
("¡Baja, Chispa!","Lo ayudan a aterrizar con la manta de Copito.","La sombra gigante vuelve, más cerca. ¿Los está buscando?"),
("La mochila de aventuras","Preparan el viaje. Copito quiere llevar todo; aprenden a elegir lo importante.","Alguien se metió en la mochila. ¿Quién viene de polizón?"),
("El puente que canta","Primera prueba: cada tabla suena distinto y hay que tocar la canción correcta.","Falta la última nota. ¿Cuál será?"),
("El bosque de las risas","Segunda prueba: los árboles solo abren camino si alguien ríe.","Copito está triste y no puede reír. ¿Qué le pasa?"),
("Copito extraña su casa","Copito cuenta lo que siente y sus amigos lo abrazan. El bosque se abre.","Al otro lado hay una cueva oscura."),
("La cueva brillante","Les da miedo la oscuridad. Las burbujas de Chispa alumbran el camino.","Dos ojos los miran desde el fondo. ¿Quién es?"),
("El guardián dormilón","Es un oso que guarda la tercera prueba, pero se duerme a cada rato.","El oso sabe quién es la sombra. ¡Se duerme antes de decirlo!"),
("El camino de estrellas","La estrellita perdida vuelve para ayudarlos y les marca el camino.","La última estrella está apagada. ¿Cómo cruzan?"),
("El mar de nubes","Cruzan en un barco sobre las nubes, empujados por la nubecita.","¡Tormenta! El barco se separa. ¿Dónde está Chispa?"),
("¿Dónde estás, Chispa?","Lo buscan con su canción del «toc, toc».","De lejos alguien contesta… pero suena muy grande."),
("La isla de los huevos","Llegan a la isla del mapa. Hay nidos enormes, todos vacíos menos uno.","La sombra gigante aterriza justo detrás de ellos."),
("La sombra","Se dan vuelta con miedo… y ella también tiene lágrimas. Hace «toc, toc».","Chispa conoce ese ritmo. ¿Quién es?"),
("¡Mamá!","Era su mamá, que lo buscaba desde el primer día. Gran abrazo.","Chispa ya tiene casa. ¿Y ahora Bouncy tiene que despedirse?"),
("Amigos para siempre","La mamá los lleva volando a casa. Fiesta con todos los amigos del viaje.","Entre las flores aparece otro huevo… (segunda temporada)")]
assert len(C)==30
d=Document(); s=d.sections[0]; s.page_width,s.page_height=Cm(21.6),Cm(27.9)
for a in("left_margin","right_margin"): setattr(s,a,Cm(1.9))
s.top_margin=s.bottom_margin=Cm(1.8); d.styles["Normal"].font.name="Calibri"; d.styles["Normal"].font.size=Pt(10.5)
def h(t,n): p=d.add_heading(t,n); [setattr(r.font.color,"rgb",RGBColor(0x1B,0x1B,0x4B)) for r in p.runs]; return p
h("Bouncy y el huevo misterioso",0)
d.add_paragraph("Serie de Bouncy Jax · 30 capítulos, uno por día · niños de 2 a 6 años · propuesta para aprobar")
d.add_paragraph("Bouncy encuentra un huevo gigante en el jardín. ¿Qué hay adentro? Nace Chispa, un dragoncito que estornuda burbujas, y Bouncy y Copito emprenden un viaje para encontrar a su mamá. Mientras tanto, una sombra enorme los sigue desde el cielo.")
h("Cómo mantener a los niños pendientes",1)
for t in("Tres misterios que se van resolviendo: qué hay en el huevo (capítulos 1 a 10), de dónde viene Chispa (11 a 20) y de quién es la sombra (7 a 29).",
"Cada capítulo resuelve su propio problema y termina con una pregunta nueva. Así funciona también para quien lo ve suelto.",
"La intriga es suave. Nunca termina con alguien herido, solo o en peligro, porque muchos lo verán antes de dormir.",
"Un sonido que se repite, el «toc, toc», aparece desde el capítulo 2 y es la clave del final. Los niños lo pueden hacer en casa."): d.add_paragraph(t,style="List Bullet")
h("Estructura de cada capítulo (45 a 60 segundos)",1)
d.add_paragraph("Resumen de 5 segundos con lo que pasó ayer; problema del día y dos intentos graciosos; solución entre amigos; pregunta final, con Bouncy mirando a cámara: «¿Tú qué crees?».")
def tabla(a,b,t):
    h(t,1); q=d.add_table(rows=1,cols=3); q.style="Light Grid Accent 1"; q.autofit=False; W=(Cm(4.2),Cm(7.6),Cm(6.0))
    for c,x in zip(q.rows[0].cells,("Día y título","Qué pasa","Cómo termina")): c.text=x
    e=OxmlElement("w:tblHeader"); e.set(qn("w:val"),"true"); q.rows[0]._tr.get_or_add_trPr().append(e)
    for i in range(a,b):
        r=q.add_row(); x=OxmlElement("w:cantSplit"); r._tr.get_or_add_trPr().append(x); r.cells[0].text=f"{i+1}. {C[i][0]}"; r.cells[1].text=C[i][1]; r.cells[2].text=C[i][2]
    for r in q.rows:
        for c,w in zip(r.cells,W):
            c.width=w
            for p in c.paragraphs: p.paragraph_format.space_after=Pt(2); [setattr(u.font,"size",Pt(9.5)) for u in p.runs]
tabla(0,10,"Parte 1. El huevo (días 1 a 10)"); tabla(10,20,"Parte 2. Chispa (días 11 a 20)"); tabla(20,30,"Parte 3. El viaje a casa (días 21 a 30)")
h("Producción",1)
for t in("Personajes nuevos: el huevo, Chispa, el pajarito, el oso guardián y la mamá dragón. Vuelven la estrellita y la nubecita.",
"Escenarios nuevos: lago, interior del árbol, puente, bosque, cueva, mar de nubes e isla. Los demás ya existen.",
"Conviene empezar a publicar con al menos 10 capítulos terminados, para no fallar ningún día.",
"Todos van numerados en el título y en una lista de reproducción propia, en orden, para que YouTube los pase seguidos."): d.add_paragraph(t,style="List Bullet")
d.save("Bouncy_Jax_Serie_30_dias_El_huevo_misterioso.docx")
