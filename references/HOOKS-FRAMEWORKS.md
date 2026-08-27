# Modo /hooks: variaciones de copy a partir de un ganador (sin volver a grabar)

## Para qué sirve

Ya tienes un video que funciona. Meta rota hasta 5 textos primarios por anuncio y aprende cuál convierte.
`/hooks` te da 20–200 textos primarios + títulos + descripciones derivados del mismo ángulo, clasificados
por framework, registro emocional y nivel de conciencia, para alimentar la siguiente ronda sin grabar.

## Entrada

```
/hooks --seed="Es que yo no soy bueno para la tecnología" \
       --audiencia="dueños de negocio 35-60, equipos de menos de 10, frío" \
       --count=50 \
       --frameworks=PAS,BAB,AIDA,pattern-interrupt,social-proof,fear-appeal,curiosity-gap
```

- `seed` de menos de 5 palabras → pide más contexto antes de generar.
- `count` > 200 → tope 200. Sin `count` → 30. Sin `frameworks` → los 7.

## Los 7 frameworks (y cómo se ven en 125 caracteres)

| Framework | Estructura | Ejemplo |
|---|---|---|
| **PAS** | Problema → Agitación → Solución | «'Luego voy.' Dos palabras que cuestan un implante. Valoración gratis esta semana.» |
| **BAB** | Antes → Después → Puente | «Masticabas de un lado. Hoy comes lo que quieres. La diferencia fue una cita de 20 minutos.» |
| **AIDA** | Atención → Interés → Deseo → Acción | «¿Cuándo fue tu última limpieza? Si dudaste, agenda. Es gratis y toma 20 minutos.» |
| **Pattern interrupt** | Rompe la expectativa | «Este anuncio no te va a vender nada. Solo te va a hacer una pregunta.» |
| **Social proof** | Otros como tú ya lo hicieron (solo con cifras con fuente) | «Esta semana atendimos a 40 vecinos de tu colonia. Tú también puedes venir gratis.» |
| **Fear appeal** | Consecuencia real de no actuar (nunca inventada) | «Una caries hoy son 20 minutos. En un año, un implante.» |
| **Curiosity gap** | Abre un hueco que solo el clic cierra | «Hay una razón por la que masticas de un solo lado. Te la digo en la valoración.» |

## Clasificadores

- **Registro emocional:** dolor · urgencia · esperanza · curiosidad · orgullo · alivio.
- **Nivel de conciencia (Schwartz):** inconsciente · problema · solución · producto · muy consciente. El
  hook debe empatar con el nivel de la audiencia del `--audiencia`.
- **Ubicación recomendada:** REEL (hook en 3 palabras, visual) · STORY (urgencia, 15 s) · FEED (más texto,
  lectura pausada).

## Salida: `hooks-AAAA-MM-DD.csv`

Primeras líneas (comentarios con `#`): seed, audiencia, total, desglose por framework, **top 3 a probar
primero** con una razón cada uno, y la nota operativa: «correr 5–10 hooks en ABO con presupuesto pequeño
por 3–4 días antes de escalar ganadores».

Columnas: `ad_name,primary_text,headline,description,framework,emotional_register,awareness_match,recommended_placement,seed_angle`
Nombre: `hook_{framework}_{registro}_{NNN}` (ej. `hook_PAS_dolor_001`).

## Reglas

- Todo pasa la lista negra de `ESCRITURA-NATURAL.md` §2 y `COMPLIANCE.md`.
- Textos primarios ≤125 caracteres visibles; títulos ≤40; descripciones ≤30.
- Fear appeal solo con consecuencias reales y verificables. Nunca promesas de ingreso.
- Social proof solo con cifras que `MI-NEGOCIO.md` respalda.
- Sin emojis en la versión base (se prueban aparte).
