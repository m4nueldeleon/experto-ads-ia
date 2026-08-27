# -*- coding: utf-8 -*-
"""Render del documento de grabación en Markdown: resumen, fichas por oferta, plan de prueba y anexos A/B/C."""
import collections

ESTADO = {"ok": "✅", "recortar": "⚠️ recortar", "corto": "ℹ️ corto"}


def nombre_talento(data, codigo):
    t = data["talentos"].get(codigo, {})
    return t.get("nombre", codigo) if isinstance(t, dict) else str(t)


def agrupar_por_set(ads):
    grupos = collections.OrderedDict()
    for a in ads:
        grupos.setdefault(a["set"].split("·")[0].strip(), []).append(a)
    return grupos


def _ads_de(data, **filtro):
    return [a for a in data["ads"] if all(a.get(k) == v for k, v in filtro.items())]


def _pickups(data, ad):
    return data["embudos"][ad["embudo"]].get("pickups", [])


def resumen_md(data):
    L = []
    talentos = list(data["talentos"].keys())
    L.append(f"# Anuncios de la semana · {data['semana']} · {data['negocio']}\n")
    L.append(f"> Generado con **Experto en Ads con IA** desde `anuncios.json`. Sesión de grabación propuesta: "
             f"**{data['grabacion']}**. Lectura de resultados: 72 h después de subir.\n")
    L.append("## Resumen de la semana\n")
    L.append("| Oferta | Anuncios | " + " | ".join(nombre_talento(data, t) for t in talentos) + " | A dónde lleva | Métrica a vencer |")
    L.append("|---|---:|" + "---:|" * len(talentos) + "---|---|")
    for k, e in data["embudos"].items():
        lst = _ads_de(data, embudo=k)
        c = collections.Counter(a["talento"] for a in lst)
        L.append(f"| **{k} · {e['nombre']}** | {len(lst)} | " + " | ".join(str(c.get(t, 0)) for t in talentos)
                 + f" | `{e['landing']}` | {e['metrica']} |")
    n = len(data["ads"])
    L.append(f"\n**Total: {n} anuncios.** Con las tomas B (3 hooks alternos por anuncio) y los pickups por ciudad, "
             f"pauta recibe {n * 4}+ variantes de una sola sesión.\n")
    L.append("### Sesión de grabación (tiempo estimado)\n")
    L.append("| Talento | Sets | Anuncios | Minutos de guion | Sesión con tomas B/C y pickups |")
    L.append("|---|---|---:|---:|---:|")
    for t in talentos:
        lst = _ads_de(data, talento=t)
        if not lst:
            continue
        secs = sum(a["_real"] for a in lst)
        L.append(f"| {nombre_talento(data, t)} | {' → '.join(agrupar_por_set(lst).keys())} | {len(lst)} | "
                 f"{round(secs / 60, 1)} | ~{len(lst) * 6 + 10} min |")
    if data.get("decisiones"):
        L.append("\n### Decisiones que quedan para el dueño (los dos caminos ya están construidos)\n")
        for i, d in enumerate(data["decisiones"], 1):
            L.append(f"{i}. **{d['pregunta']}** — {d['opciones']}")
    L.append("\n### Chequeo automático de duración\n")
    L.append(f"| ID | Objetivo | Palabras | Duración real ({data['ppm']} ppm + pausas) | Estado |")
    L.append("|---|---:|---:|---:|---|")
    for a in data["ads"]:
        L.append(f"| {a['id']} | {a['duracion']} s | {a['_palabras']} | {a['_real']} s | {ESTADO[a['_estado']]} |")
    L.append("\n---\n")
    return L


def ficha_md(data, a):
    L = [f"### {a['id']} · «{a['titulo']}» · {nombre_talento(data, a['talento'])}\n", "| Campo | Valor |", "|---|---|"]
    for etiqueta, clave in [("Arquetipo", "arquetipo"), ("Público", "temperatura"), ("Objetivo", "objetivo"),
                            ("Set", "set"), ("Vestuario", "vestuario"), ("Plano", "plano")]:
        L.append(f"| {etiqueta} | {a[clave]} |")
    L.append(f"| Duración real | {a['_real']} s ({a['_palabras']} palabras a {data['ppm']} ppm + pausas) · objetivo {a['duracion']} s |")
    L.append(f"| Hipótesis | {a['hipotesis']} |")
    L.append(f"| Métrica de éxito | {a['metrica']} |")
    L.append(f"| Archivo | `{a['archivo']}` |\n")
    L.append("**Guion marcado** (negritas = énfasis · (pausa) · [intención] · ⟦CIUDAD⟧ = pickup)\n")
    L.append("| Seg. | Intención | Texto |")
    L.append("|---|---|---|")
    for t, i, x in a["_bloques"]:
        L.append(f"| {t} | {i} | {x or '—'} |")
    L.append("")
    L.append("**Hooks alternos (tomas B):** " + " · ".join(f"«{h}»" for h in a["hooks_alt"]))
    if a.get("pickup"):
        L.append(f"\n**Línea de pickup por ciudad:** «{a['pickup']}»")
    L.append("\n**Producción**\n")
    L.append("- Subtítulos clave: " + " · ".join(f"{c['t']} «{c['texto']}»" for c in a["_captions"]))
    L.append("- B-roll: " + " | ".join(a["broll"]))
    L.append(f"- Tarjeta: {a['tarjeta']}")
    L.append(f"- Música: {a['musica']}")
    if a.get("disclaimer"):
        L.append(f"- Aviso en pantalla: {a['disclaimer']}")
    L.append("\n**Copy de Meta**\n")
    for j, p in enumerate(a["copy"]["primarios"], 1):
        L.append(f"- Texto primario {j}: {p}")
    cp = a["copy"]
    L.append(f"- Título: {cp['titulo']}  \n- Descripción: {cp['descripcion']}  \n- Botón: {cp['boton']}  \n- URL: `{cp['url']}`\n")
    return L


def ofertas_md(data):
    L = []
    for k, e in data["embudos"].items():
        L.append(f"## {k} · {e['nombre']}\n")
        L.append(f"- **A dónde lleva:** `{e['landing']}`  \n- **Objetivo:** {e['objetivo']}  \n- **Métrica a vencer:** {e['metrica']}")
        if e.get("contexto"):
            L.append(f"- **Contexto:** {e['contexto']}")
        if e.get("pickups"):
            L.append("- **Ciudades / fechas (pickups):** " + " · ".join(e["pickups"]))
        L.append("")
        for a in _ads_de(data, embudo=k):
            L.extend(ficha_md(data, a))
    return L


def plan_md(data):
    L = ["---\n", "## Plan de prueba (cómo se sube)\n",
         "- **Estructura:** por oferta, 1 campaña CBO de prueba · 1 conjunto · 3 anuncios (mismo video con 3 hooks = tomas B, "
         "o 3 videos del mismo arquetipo). 72 h sin tocar. Ganador = >30 % mejor que el #2 (`references/PLAN-DE-PRUEBA.md`)."]
    for k, e in data["embudos"].items():
        pres = e.get("presupuesto", "presupuesto diario = 3 × costo objetivo por resultado")
        L.append(f"- **{k} · {e['nombre']}:** {pres} · métrica a vencer: {e['metrica']}" + (f" · audiencia: {e['audiencia']}" if e.get("audiencia") else ""))
    L.append("- **Copy:** cada video lleva sus 3 textos primarios (Meta los rota) y se duplica el mejor con/sin emojis.")
    L.append("- **Lectura a 72 h:** costo por resultado contra la métrica de cada oferta; apagar lo que supere 1.5× el objetivo; "
             "ganadores a «iterar al ganador». Registrar en `LECCIONES.md`.\n")
    return L


def anexo_a_md(data):
    L = ["---\n", "## Anexo A · Guía de edición (para el editor)\n",
         "**Reglas generales:** maestro 9:16 (1080×1920) + recorte 4:5 (1080×1350). Zona segura: sin texto en los 250 px inferiores "
         "ni 180 px superiores. Subtítulos siempre, palabra por palabra, blancos con borde; la palabra en negritas del guion en el color "
         "de énfasis del talento. Máx. 3 insertos de b-roll de ≤2 s, material real (nunca personas generadas por IA). Música solo como cama "
         "bajo −18 dB; nunca en el hook. Export H.264 1080p 30 fps 12–16 Mb/s, AAC 192 kb/s. Miniatura = frame del hook con la frase en grande. "
         "Nombre de archivo exacto (abajo) + sufijos `_H1 _H2 _H3` para hooks alternos y `_Ciudad` para versiones por ciudad. Prohibido: FINAL / ULTIMO / v2.\n"]
    for a in data["ads"]:
        L.append(f"### {a['id']} · «{a['titulo']}» · {nombre_talento(data, a['talento'])} · {a['_real']} s")
        L.append(f"- **Archivo:** `{a['archivo']}`")
        L.append("- **Estructura de cortes:** " + " → ".join(f"{t} s {i.strip('[]')}" for t, i, _ in a["_bloques"]))
        L.append(f"- **Plano que recibirás:** {a['plano']}")
        L.append("- **Subtítulos clave:** " + " · ".join(f"{c['t']} «{c['texto']}»" for c in a["_captions"]))
        L.append("- **B-roll:** " + " | ".join(a["broll"]))
        L.append(f"- **Tarjeta:** {a['tarjeta']}")
        L.append(f"- **Música:** {a['musica']}")
        if a.get("disclaimer"):
            L.append(f"- **Aviso en pantalla:** {a['disclaimer']}")
        if a.get("pickup"):
            L.append(f"- **Versiones por ciudad:** misma línea de tiempo; se sustituye el pickup «{a['pickup']}» y la tarjeta. "
                     "Ciudades: " + " · ".join(_pickups(data, a)))
        L.append("- **Hooks alternos (tomas B) → exportar como _H1/_H2/_H3:** " + " · ".join(f"«{h}»" for h in a["hooks_alt"]))
        L.append("")
    return L


def anexo_b_md(data):
    L = ["---\n", "## Anexo B · Guía del talento (solo el guion)\n",
         "Cómo leerlo: **negritas** = golpea esa palabra · (pausa) medio segundo · (pausa larga) un segundo · [intención] es cómo se dice "
         "el bloque · ⟦CIUDAD⟧ se graba aparte, una vez por ciudad, seguidas. Siempre a cámara, frases cortas, y si te equivocas, repite la "
         "frase desde el principio sin cortar.\n"]
    for t in data["talentos"]:
        lst = _ads_de(data, talento=t)
        if not lst:
            continue
        L.append(f"## {nombre_talento(data, t)}\n")
        for s, grupo in agrupar_por_set(lst).items():
            L.append(f"### Set: {s}\n")
            for a in grupo:
                L.append(f"#### {a['id']} · «{a['titulo']}» · {a['_real']} s · {a['_palabras']} palabras")
                L.append(f"*Vestuario: {a['vestuario']}.*\n")
                for b in a["guion"]:
                    L.append(f"{b.get('intencion', '')}  \n{b.get('texto', '')}\n" if b.get("texto") else f"{b.get('intencion', '')}\n")
                L.append("**Hooks alternos (di los tres seguidos, a cámara):**")
                L += [f"- «{h}»" for h in a["hooks_alt"]]
                if a.get("pickup"):
                    L.append(f"\n**Pickup por ciudad (una vez por ciudad, 2 s de aire entre cada una):** «{a['pickup']}»")
                    L.append("Ciudades: " + " · ".join(_pickups(data, a)))
                L.append("")
    return L


def anexo_c_md(data):
    L = ["---\n", "## Anexo C · Hoja de rodaje\n"]
    for t in data["talentos"]:
        lst = _ads_de(data, talento=t)
        if not lst:
            continue
        L.append(f"### {nombre_talento(data, t)} · {data['grabacion']}\n")
        L.append("| # | Set | ID | Título | Dur. | Tomas | Pickups |")
        L.append("|---:|---|---|---|---:|---|---|")
        n = 1
        for s, grupo in agrupar_por_set(lst).items():
            for a in grupo:
                pk = f"{len(_pickups(data, a))} ciudades" if a.get("pickup") else "—"
                L.append(f"| {n} | {s} | {a['id']} | {a['titulo']} | {a['_real']} s | A completa · B×3 hooks · C solo CTA | {pk} |")
                n += 1
        L.append("")
    L.append("**Checklist:** micrófono de solapa ✓ · tono de sala 10 s por set ✓ · tarjetas impresas con las líneas de ciudad ✓ · "
             "utilería del guion ✓ · agua ✓ · el guion en el prompter SIN notas de producción ✓\n")
    return L


def build_md(data):
    return "\n".join(resumen_md(data) + ofertas_md(data) + plan_md(data) + anexo_a_md(data) + anexo_b_md(data) + anexo_c_md(data))
