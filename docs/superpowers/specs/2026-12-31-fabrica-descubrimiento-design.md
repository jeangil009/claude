# Fábrica, capa 1: descubrimiento de ideas para Falla Estructural

Fecha: 2026-12-31 · Estado: pendiente de aprobación

## Propósito
Encontrar temas que ya demostraron funcionar en YouTube, para que el canal Falla
Estructural elija mejor qué producir. El criterio del dueño del canal queda escrito
en un archivo y mejora cada búsqueda.

## Alcance
Incluye: buscar, medir, proponer, registrar sí/no con su razón.
No incluye: ejecución automática o programada, guiones, producción, publicación,
otras plataformas. No resuelve retención ni compartidos.

## Enfoques considerados
| Enfoque | A favor | En contra |
|---|---|---|
| A. YouTube Data API | Gratis | Solo YouTube; cupo diario |
| B. Klint (conector del artículo) | TikTok, Instagram, X y Reddit además | Cuenta nueva; créditos limitados |

Elegido: **A** (decisión del dueño, 2026-12-31).

Cambio propuesto el 2026-12-31, pendiente de aprobación: usar una clave de API propia
de Google en lugar de la conexión de Composio, porque su cupo es compartido y ese día
estaba agotado. La clave se guarda como secreto del entorno, nunca en el repositorio.

## Funcionamiento
Se activa con "busca ideas".
1. Lee el archivo de criterio (`corpus.jsonl`).
2. Busca videos sobre fallas de ingeniería en español e inglés. Las consultas salen
   de una lista base más los temas de los "sí".
3. Descarta los ya juzgados, el propio canal y los temas ya producidos.
4. Compara cada video con la mediana de vistas de su canal, en el mismo formato
   (Short o largo).
5. Muestra hasta 10, uno por línea: título, enlace, vistas, veces sobre la mediana,
   fecha y ángulo propuesto.
6. El dueño responde sí o no con una frase. Se guarda cada respuesta.
7. Un "sí" puede pasar a guion, que se aprueba antes de producir.

También: "guarda este <enlace>" y "muéstrame los sí".

## Reglas de selección (propuestas, ajustables)
- Al menos 3 veces la mediana de los últimos 30 videos del canal en ese formato.
- Al menos 10,000 vistas y publicado en los últimos 12 meses.
- Canal con menos de 8 videos comparables: se descarta.
- Máximo 2 candidatos por canal y por tema.
- Máximo 8 llamadas de búsqueda por ejecución (`search.list` es la llamada cara).
- Si salen menos de 10, se muestran los que haya; no se rellena con videos que no cumplan.

## Partes
- `.claude/skills/busca-ideas/SKILL.md`: instrucciones del flujo.
- `.claude/skills/busca-ideas/outliers.py`: mediana, filtros y orden, con pruebas.
- `corpus.jsonl`: una línea por video: id, enlace, título, canal, vistas, múltiplo,
  decisión, razón, fecha.

## Datos y restricciones
- El repositorio es público: `corpus.jsonl` **no se versiona** (va en `.gitignore`).
  Su copia maestra está en la carpeta privada de respaldo en Google Drive; se baja al
  empezar y se sube tras las respuestas.
- Solo se leen datos públicos; no se usa la cuenta del canal.
- Si el cupo de la API se agota, se informa y se muestra lo ya medido.
- El enlace y las cifras salen de la API; nada se estima.

## Queda a criterio de quien construya
Consultas base, formato interno de la lista y forma de sincronizar con Drive.
