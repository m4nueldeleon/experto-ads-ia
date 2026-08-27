# 📣 Experto en Ads con IA

**Dile qué vendes y qué semana es. Recibe los guiones de tus anuncios listos para grabar, editar y subir.**

Una skill gratuita de [Claude Code](https://claude.com/claude-code) que hace el trabajo de un director
creativo + media buyer para tus anuncios de video en **Facebook e Instagram**:

- 🎯 **Elige el arquetipo correcto** para cada público (frío, tibio, caliente) y cada objetivo (registro, cita, venta)
- ✍️ **Escribe guiones con voz humana** — sin clichés de IA, con tus muletillas, tus historias y tu forma de hablar
- 🎬 **Documento de grabación por capas**: la persona que habla a cámara lee SOLO su guion; cámara y editor reciben SOLO su parte
- 🏙️ **Un video, muchas ciudades**: líneas `⟦CIUDAD⟧` que se graban aparte, sin volver a grabar el anuncio
- ⏱️ **Duración calculada por palabras**: te avisa qué recortar antes de llegar al set
- 📝 **Copy de Meta listo**: 3 textos primarios, título, descripción, botón y URL con UTM por anuncio
- 🧪 **Plan de prueba**: cómo subirlo (3 variantes, 72 h, ganador >30 %), cómo iterar al ganador y cómo rescatar lo cansado
- 🛡️ **Filtro de cumplimiento**: lista negra de promesas, avisos obligatorios, reglas de Meta y FTC
- 🪝 `/hooks` — hasta 200 variaciones de copy a partir de tu anuncio ganador, sin volver a grabar
- 🔍 `/spy` — qué está haciendo tu competencia en la Biblioteca de anuncios de Meta, y qué ángulos probar
- 📚 **Aprende contigo**: cada lunes registra qué funcionó en `LECCIONES.md` y lo usa la semana siguiente

## Instalación (1 minuto)

Necesitas [Claude Code](https://claude.com/claude-code) instalado. Después, en tu terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/m4nueldeleon/experto-ads-ia/main/install.sh | bash
```

O manual:

```bash
git clone https://github.com/m4nueldeleon/experto-ads-ia.git ~/.claude/skills/experto-ads-ia
```

> 🐣 ¿Nunca has usado una terminal? Sigue el **[TUTORIAL.md](TUTORIAL.md)** — paso a paso desde cero.

## Uso

Crea una carpeta para tus anuncios, abre Claude Code ahí y escribe:

```
Anuncios para esta semana
```

La primera vez te hace **9 preguntas** sobre tu negocio (qué vendes, a quién, quién habla a cámara, qué
no se puede decir…) y las guarda en `MI-NEGOCIO.md`. Después ya no pregunta: escribe.

Lo que recibes en tu carpeta:

| Archivo | Para quién |
|---|---|
| `ANUNCIOS-<semana>.md` y `dist/anuncios.html` | Tú: resumen de la semana, cada anuncio con sus 3 capas, plan de prueba |
| `dist/anexo-A-edicion.html` | El editor: cortes, subtítulos, b-roll, tarjeta, música, nombre de archivo |
| `dist/anexo-B-talento.html` | Quien habla a cámara: solo el guion, con énfasis, pausas e intención |
| `dist/anexo-C-rodaje.html` | Cámara: orden de grabación por set, tomas A/B/C, pickups de ciudad |
| `anuncios.json` | La fuente única: corrige aquí y vuelve a generar |

También puedes pedir cosas específicas:

```
Ads para el taller de Querétaro, 3 anuncios de 30 segundos, público frío
/hooks --seed="Es que yo no soy bueno para la tecnología" --count=50
/spy --competidores="Nombre de la página" --pais=MX
Refresh de creativos: el anuncio de la cena lleva 3 semanas y subió el costo por registro
Lee estos resultados de 72 h y dime qué apagar y qué iterar
```

## Qué hay adentro

| Carpeta | Contenido |
|---|---|
| `SKILL.md` | El cerebro: fase de entrenamiento, las 3 preguntas, arquetipos, estructura por duración, formato de entrega, modos `/hooks` y `/spy`, cierre con aprendizaje |
| `references/` | Escritura natural (12 reglas + catálogo de hooks) · 10 arquetipos · formato de grabación por capas · copy de Meta · cumplimiento · plan de prueba · frameworks de hooks |
| `templates/` | `MI-NEGOCIO.md` (tu contexto, se llena una vez) · `LECCIONES.md` (bitácora semanal) |
| `scripts/` | `build_doc.py`: de `anuncios.json` a MD + HTML + anexos, con duración calculada y chequeo de recorte. Con pruebas (`python3 -m unittest scripts/test_build.py`) |
| `ejemplos/` | Un `anuncios.json` de muestra (negocios ficticios) y su documento generado |

## Requisitos

- macOS, Linux o Windows (WSL)
- [Claude Code](https://claude.com/claude-code)
- Python 3.9+ (opcional: solo para generar el HTML y los anexos; sin Python, Claude escribe el documento a mano)
- Opcional: un MCP de Meta Ads para que lea los resultados de tu cuenta directamente

## Filosofía

No es un generador de frases bonitas. Es el **sistema completo de un equipo de pauta** — qué grabar, para
quién, cómo se dice, cómo se produce, cómo se sube, cómo se lee y cómo se aprende — codificado para que una
IA lo ejecute con criterio sobre TU negocio. Las reglas vienen de escribir y medir anuncios reales para
dueños de negocio de 35 a 60 años en México y Estados Unidos, y de las mejores prácticas públicas de copy
directo. Lo que no tiene fuente, no se dice.

## Licencia

MIT — úsala, modifícala y compártela. Creada por [Manuel de León](https://www.instagram.com/manueldeleonmjr).
