# Ejemplo: `anuncios.json` → documento de grabación

`anuncios.json` es la única fuente de verdad de una ronda de anuncios. Claude lo escribe; tú lo corriges
ahí (nunca en el MD generado) y vuelves a correr:

```bash
python3 ~/.claude/skills/experto-ads-ia/scripts/build_doc.py anuncios.json
```

Sale `ANUNCIOS-<semana>.md` y la carpeta `dist/` con `anuncios.html` (ábrelo en el navegador) y los tres
anexos para mandar a cada quien o importar a Google Docs / Word.

## Campos del documento

| Campo | Qué es |
|---|---|
| `semana` | Fecha de la semana (AAAA-MM-DD); va en el nombre del archivo |
| `negocio`, `grabacion` | Nombre del negocio y sesión de grabación propuesta |
| `ppm` | Palabras por minuto para calcular la duración (155 por defecto) |
| `talentos` | Código → `{nombre, color}` de cada persona que habla a cámara |
| `embudos` | Código → oferta: `nombre, landing, objetivo, metrica` (+ `contexto, pickups, presupuesto, audiencia`) |
| `decisiones` | Opcional: preguntas que quedan para el dueño con los dos caminos construidos |
| `ads` | La lista de anuncios (abajo) |

## Campos de cada anuncio

`id` · `embudo` · `titulo` · `talento` · `arquetipo` · `temperatura` · `objetivo` · `duracion` (segundos
objetivo) · `set` · `vestuario` · `plano` · `hipotesis` · `metrica` · `guion` (lista de `{intencion, texto}`;
el texto usa `**negritas**`, `(pausa)`, `(pausa larga)`, `/` y `⟦CIUDAD⟧`) · `pickup` (línea que se graba
por ciudad, o `null`) · `hooks_alt` (tomas B) · `captions` (subtítulos clave `{t, texto}`, escritos sobre
la duración objetivo; el script los reescala) · `broll` · `tarjeta` · `musica` · `disclaimer` · `archivo`
(nombre de archivo del video) · `copy` (`primarios` ×3, `titulo`, `descripcion`, `boton`, `url` con UTM).

El script te avisa si un anuncio hay que **recortar** (más de 15 % sobre la duración objetivo). Los
negocios y URLs de este ejemplo son ficticios (`example.com`).
