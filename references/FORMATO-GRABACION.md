# El documento de grabación: un formato que editor, camarógrafo y talento leen sin preguntar

## El problema que resuelve

Un guion suele llegar como un bloque de texto. El camarógrafo no sabe cuántas tomas son, el editor no
sabe dónde va la tarjeta de la fecha, y el talento lee cosas que no son suyas (notas de producción,
links, copy de Meta). Resultado: preguntas, retakes y versiones que no se pueden reutilizar por ciudad.

## La regla: un anuncio = una ficha de 3 capas, y cada rol lee SOLO su capa

```
┌────────────────────────────────────────────────────────────┐
│  CAPA 1 · FICHA (1 tabla)          → todos                 │
│  ID · oferta · talento · arquetipo · duración · set · CTA  │
├────────────────────────────────────────────────────────────┤
│  CAPA 2 · GUION MARCADO            → talento + prompter    │
│  Solo lo que se dice. Negritas = énfasis. (pausa).         │
│  [intención] al inicio de cada bloque. Nada más.           │
├────────────────────────────────────────────────────────────┤
│  CAPA 3 · PRODUCCIÓN               → cámara + editor       │
│  Plano · tomas · pickups por ciudad · subtítulos · b-roll  │
│  tarjeta · música · export · nombre de archivo · copy Meta │
└────────────────────────────────────────────────────────────┘
```

Al final del documento van tres anexos que **repiten** la capa 2 (Anexo B, talento) y la capa 3
(Anexo A, editor) ya separadas, más la hoja de rodaje (Anexo C, cámara), para imprimir o mandar por
WhatsApp a cada quien sin el resto. `scripts/build_doc.py` los genera solos.

## Convenciones del guion marcado (capa 2)

| Marca | Significa | Ejemplo |
|---|---|---|
| **negritas** | Palabra que se golpea (volumen +, más lento) | «Eso **no** es una empresa.» |
| (pausa) | Silencio de ~0.5 s | «Emprendiste para tener tiempo. (pausa) ¿Y cuánto tiempo tienes?» |
| (pausa larga) | ~1 s, antes del CTA o tras el golpe | |
| [intención] | Cómo se dice el bloque, en 3–6 palabras | [serio, como quien avisa a un amigo] |
| ⟦CIUDAD⟧ ⟦FECHA⟧ | Línea que se graba aparte, una por ciudad o fecha | «Nos vemos en ⟦CIUDAD⟧ el ⟦FECHA⟧.» |
| / | Cambio de idea; el editor puede cortar aquí | |
| 👁 cámara | Mirar al lente (por defecto siempre) · 👁 fuera = mirar a la persona u objeto | |

Reglas: el talento no ve links, ni copy de Meta, ni notas de edición. Frases de ≤15 palabras. La
duración se calcula por palabras (150–160 por minuto en español) más pausas.

## Convenciones de producción (capa 3)

**Bloque cámara**
- Set (casa / oficina / consultorio / local / exterior) y vestuario. Se agrupan los guiones por set para
  grabar todo lo del mismo set seguido.
- Plano: PM (plano medio, hablando a cámara), PP (primer plano para el golpe), PG (plano general para el
  pattern interrupt corporal).
- Tomas: A = completa; B = solo hook (3 variantes, cambiando la primera frase); C = solo CTA.
- Pickups ⟦CIUDAD⟧: el talento dice la línea de ciudad/fecha una vez por ciudad, seguidas, mirando a
  cámara, con 2 s de aire entre cada una. Se registran en una hoja: ciudad · fecha · hora · sede.
- Audio: micrófono de solapa + 10 s de "tono de sala" por set. Nada de música en el set.

**Bloque edición**
- Formato maestro 9:16 (1080×1920) + recorte 4:5 (1080×1350) para feed. Zona segura: nada de texto en
  los 250 px inferiores ni en los 180 px superiores.
- Estructura de cortes por segundos (hook / contexto / puntos / golpe / CTA) con marcas de tiempo.
- Subtítulos siempre (la mayoría ve sin audio): palabra por palabra, blancos con borde, la palabra en
  negritas del guion resaltada con el **color de énfasis del talento** (`MI-NEGOCIO.md` §4).
- Tarjeta de evento o de oferta: entra en el segundo indicado y se queda hasta el final. Versión por
  ciudad = misma línea de tiempo, se cambia la tarjeta y el pickup.
- B-roll: máximo 3 insertos por anuncio, de ≤2 s, de material real (tu local, tu equipo, un evento
  anterior). Cero personas generadas por IA. Fondos o arte generados sí; texto dentro de imagen, nunca.
- Aviso en pantalla al final si hay cualquier resultado: «Los resultados varían según el esfuerzo,
  contexto y circunstancias individuales.» (USA: «Results not typical»).
- Música: solo cama sutil bajo −18 dB, sube en el CTA. Nunca en el hook.
- Export: H.264, 1080p, 30 fps, 12–16 Mb/s, AAC 192 kb/s. Miniatura = frame del hook con la frase en grande.

**Nombre de archivo (se alinea con la convención del Administrador de anuncios)**
`[TALENTO] [Set] [Ciudad] [DD/MM/AA] [Hook corto] | [PÁGINA]`
Ej.: `DRA Consultorio 04/09/26 Ahorita no me duele | CLINICA`
Ej.: `MEN Casa ⟦Ciudad⟧ ⟦DD/MM/AA⟧ Un empleo que te compraste | TALLER`
Variantes de hook: sufijo `_H1 _H2 _H3`. Variante de CTA: `_CTA-A _CTA-B`. Versión por ciudad: `_Ciudad`.
Prohibido: FINAL / ULTIMO / v2 (nombre = convención, y punto).

## Hoja de rodaje (una por talento y por sesión)

```
HOJA DE RODAJE · [Talento] · [Fecha] · Sets: Casa → Oficina
Duración estimada: 75 min · Vestuario: 2 cambios

SET CASA (sillón, luz de ventana)
  1. AD-TALLER-MEN-01  Un empleo que te compraste (40 s)  Tomas A, B×3, C  + pickups 2 ciudades
  2. AD-TALLER-MEN-02  …
SET OFICINA (escritorio, luz key + rim)
  3. AD-TALLER-MEN-03  …
PICKUPS DE CIUDAD (todos seguidos, 2 s de aire):  Querétaro 12 sep · León 14 sep
CHECK: micrófono ✓ · tono de sala ✓ · tarjetas de ciudad impresas ✓ · agua ✓ · prompter sin notas ✓
```

## Por qué así (lo que se probó y falló antes)

- Guiones con producción mezclada → el talento lee instrucciones al aire. Separar capas lo elimina.
- Grabar el anuncio completo por ciudad → 8 grabaciones por hook. Con ⟦CIUDAD⟧ es 1 grabación + 8 líneas
  de 4 segundos.
- Nombres de archivo «FINAL», «ULTIMO», «v2» → tres archivos de 2.5 GB del mismo video y nadie sabe cuál
  es. Nombre = convención, y punto.
