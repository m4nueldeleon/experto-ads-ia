# 📣 Tutorial paso a paso — Experto en Ads con IA

**Para quien nunca ha tocado una terminal.** Al final de este tutorial vas a poder decirle a la
inteligencia artificial «anuncios para esta semana» y recibir los guiones de tus anuncios de Facebook e
Instagram listos para grabar — con una guía para quien habla a cámara, otra para el editor y otra para
cámara. Sin agencia.

Tiempo total la primera vez: **~20 minutos** (15 de instalación, 5 de contarle tu negocio). Después:
una frase cada semana.

---

## PASO 1 — Instala Claude Code (una sola vez)

Claude Code es la inteligencia artificial de Anthropic que trabaja en tu computadora.

1. Entra a **https://claude.com/claude-code** y sigue las instrucciones de descarga.
2. En Mac: abre la app **Terminal** (búscala con la lupa 🔍 Spotlight, escribe «Terminal»).
   En Windows: instala primero **WSL** (busca «instalar WSL» — es un clic) y abre Ubuntu.
3. Escribe esto y presiona Enter:
   ```
   claude
   ```
4. La primera vez te pedirá iniciar sesión con tu cuenta de Claude. Hazlo y listo.

> 💡 Necesitas un plan de pago de Claude (Pro o superior) para usar Claude Code.

---

## PASO 2 — Instala la skill (una sola vez)

En la misma terminal, copia y pega esta línea completa y presiona Enter:

```
curl -fsSL https://raw.githubusercontent.com/m4nueldeleon/experto-ads-ia/main/install.sh | bash
```

Cuando veas el mensaje ✅ **Skill instalada**, ya quedó.

---

## PASO 3 — Crea tu carpeta de anuncios

1. Crea una carpeta en tu computadora, por ejemplo `mis-anuncios`. Ahí van a vivir tus guiones, tu
   ficha de negocio y tus lecciones semana a semana.
2. Abre la terminal **en esa carpeta**:
   - Mac: escribe `cd ` (con espacio), arrastra la carpeta a la ventana de la terminal, presiona Enter.
   - Windows (WSL): igual, o navega con `cd` hasta la carpeta.
3. Escribe `claude` y presiona Enter.

---

## PASO 4 — Cuéntale tu negocio (una sola vez, 5 minutos)

Escribe:

```
Anuncios para esta semana
```

Como es la primera vez, Claude te hará **9 preguntas en un solo mensaje**: qué vendes y a dónde lleva
el anuncio, precio y qué se puede decir, a quién le hablas (y las excusas que te dicen), quién habla a
cámara (con sus muletillas e historias), calendario, qué ya te funciona, qué NO se puede decir,
presupuesto de prueba y competidores.

Responde con lo que sepas, en tus palabras. Lo que no sepas, dilo («no sé») — lo marca como pendiente.
Claude lo guarda en `MI-NEGOCIO.md` y **no vuelve a preguntar** las siguientes semanas (lo puedes
editar cuando quieras).

Consejo: las **excusas textuales** que te dicen tus clientes («es que ahorita no tengo tiempo», «luego
te marco») son oro. Dáselas tal cual. Son los mejores hooks que existen.

---

## PASO 5 — Recibe tus anuncios

Claude escribe los guiones (mínimo 3 por oferta), calcula cuánto dura cada uno, arma el copy de
Facebook y genera los documentos. En tu carpeta aparece:

| Archivo | Qué haces con él |
|---|---|
| `dist/anuncios.html` | **Ábrelo en tu navegador.** Es el documento completo: resumen, cada anuncio, plan de prueba |
| `dist/anexo-B-talento.html` | Mándaselo a quien va a hablar a cámara (o a ti). Solo el guion: negritas = énfasis, (pausa), [intención] |
| `dist/anexo-C-rodaje.html` | Mándaselo a quien graba. Orden por set, tomas A/B/C, líneas de ciudad |
| `dist/anexo-A-edicion.html` | Mándaselo al editor. Cortes, subtítulos, b-roll, tarjeta, música, nombre del archivo |

¿Quieres cambiar algo? Díselo a Claude («hazlo más corto», «cambia el hook del segundo», «quita la
cifra») y vuelve a generar todo.

---

## PASO 6 — Graba, edita, sube

1. **Graba** con la hoja de rodaje: toma A (completa), tomas B (3 hooks alternos), toma C (solo el CTA),
   y las líneas de ciudad seguidas. Si te equivocas, repite la frase desde el principio sin cortar.
2. **Edita** con el Anexo A. El nombre del archivo ya viene decidido — úsalo tal cual.
3. **Sube** con el plan de prueba: 3 variantes en una campaña, 72 horas sin tocar, y el copy que ya
   está escrito (3 textos primarios por video).

---

## PASO 7 — El lunes: aprende

Copia los resultados de 72 horas del Administrador de anuncios (o una captura) y dile:

```
Lee estos resultados y dime qué apagar, qué escalar y qué iterar
```

Claude registra la lección en `LECCIONES.md` y la siguiente semana escribe con eso en la cabeza. Así
cada ronda es mejor que la anterior.

---

## Más cosas que puedes pedir

| Quieres… | Escribe… |
|---|---|
| Anuncios para una oferta o ciudad concreta | «Ads para el taller de Querétaro, 3 anuncios de 30 s, público frío» |
| Más variaciones del que funciona, sin grabar | «/hooks --seed="Es que yo no soy bueno para eso" --count=50» |
| Ver qué hace la competencia | «/spy --competidores="Nombre de su página" --pais=MX» |
| Renovar un anuncio cansado | «El anuncio de la cena lleva 3 semanas y subió el costo, hazme el refresh» |
| Un solo talento, un solo set | «Solo lo que pueda grabar yo en la oficina en 30 minutos» |
| Otro idioma | «Hazlos en inglés para el público de Texas» |

---

## Preguntas frecuentes

**¿Cuánto cuesta?** La skill es gratis y de código abierto. Solo pagas tu plan de Claude.

**¿Necesito saber de Facebook Ads?** No. El plan de prueba te dice exactamente cómo subirlo. Si ya
tienes quien pautea, mándale el documento: ya trae nombres de campaña, copy y URL con UTM.

**¿Sube los anuncios por mí?** No. Escribe, organiza y aprende; subirlos es tuyo (o de tu media buyer).
Si conectas un MCP de Meta Ads, Claude puede leer tus resultados directamente.

**¿Y si no tengo Python?** Funciona igual: Claude escribe el documento a mano. Python solo genera el HTML
bonito y los anexos automáticos. El instalador te dice cómo instalarlo si quieres.

**¿Funciona para mi giro?** Sí: consultorios, restaurantes, talleres, cursos, servicios, tiendas. La
skill no trae frases de nadie; se entrena con TU negocio en el Paso 4.

**¿Puedo hacerlo en otro idioma?** Sí, díselo. Las reglas de naturalidad están pensadas en español, pero
aplican igual.

**Me dio un error.** Vuelve a correr el instalador (Paso 2) y lee lo que dice: te indica exactamente qué
falta. Si sigue, abre un issue: https://github.com/m4nueldeleon/experto-ads-ia/issues

---

## ¿Qué hace por dentro? (para curiosos)

1. **Se entrena** con tu `MI-NEGOCIO.md` y tus `LECCIONES.md` (lo que ya probaste manda).
2. **Ordena cada anuncio** con tres preguntas: ¿a quién? (frío/tibio/caliente) · ¿para qué? (registro,
   cita, venta) · ¿quién habla?
3. **Elige el arquetipo**: excusa citada, vida del cliente, aviso serio, takeaway, pregunta que se
   contesta sola, objeción simulada, demostración… y evita los que salen caros (el tráiler, el estilo
   de vida, vender la herramienta en vez del resultado).
4. **Escribe con 12 reglas de naturalidad** (para el oído, frases-río y frases-golpe, concreto sobre
   abstracto, cero clichés de IA) y un test antes de entregar.
5. **Genera el documento por capas** con `scripts/build_doc.py`: duración por palabras, subtítulos
   reescalados, anexos separados.
6. **Pasa el filtro de cumplimiento** (promesas, avisos, testimonios, reglas de Meta y FTC).
7. **Te deja el plan de prueba** y, el lunes, aprende de los resultados.

Todo el conocimiento está en `SKILL.md` y `references/` — puedes leerlo, modificarlo y mejorarlo.

---

**¿Dudas o mejoras?** Abre un issue en GitHub: https://github.com/m4nueldeleon/experto-ads-ia/issues
