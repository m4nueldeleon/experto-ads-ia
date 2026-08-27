# -*- coding: utf-8 -*-
"""Render HTML del documento de grabación: versión diseñada (navegador) y versión plana (Google Docs / Word)."""
import collections
import html
import re

from render_md import agrupar_por_set, nombre_talento

PALETA = ["#B8891E", "#C9362F", "#2A32C8", "#0F6E5B", "#7A3E9D", "#B5541C"]

CSS = """
:root{--bg:#F6F4EE;--paper:#FFFFFF;--ink:#171A1F;--ink2:#4A4F58;--line:#DDD8CC;--gold:#B8891E;--gold-soft:#F3E7C8;--pausa:#7A7F88;--pick:#0F6E5B;--pick-soft:#D9EFE8;--code:#EFECE4;--warn:#C9362F}
@media (prefers-color-scheme: dark){:root{--bg:#101216;--paper:#171A20;--ink:#EDEAE2;--ink2:#A9AEB8;--line:#2A2F38;--gold:#D9AE45;--gold-soft:#2C2612;--pausa:#8E939C;--pick:#5FC9AE;--pick-soft:#12302A;--code:#1F232B;--warn:#E45A52}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-size:16px;line-height:1.55}
.wrap{max-width:1040px;margin:0 auto;padding:32px 20px 80px}
h1,h2,h3,h4{text-wrap:balance;margin:0;font-family:Georgia,"Times New Roman",serif}
h1{font-size:clamp(30px,5vw,44px);font-weight:700;line-height:1.05}
h2{font-size:26px;margin:56px 0 12px;padding-top:24px;border-top:2px solid var(--gold)}
h3{font-size:20px;margin:32px 0 8px}h4{font-size:17px;margin:20px 0 6px}
p{margin:8px 0;max-width:72ch}.lead{color:var(--ink2)}
.eyebrow{font-family:ui-monospace,Menlo,monospace;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink2)}
nav.top{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 0;margin-bottom:24px;display:flex;gap:6px;flex-wrap:wrap}
nav.top a{font-size:13px;text-decoration:none;color:var(--ink);background:var(--paper);border:1px solid var(--line);padding:6px 10px;border-radius:999px}
a:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
table{border-collapse:collapse;width:100%;font-size:14px;background:var(--paper)}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:8px;margin:12px 0}
th,td{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top;text-align:left}
th{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink2);background:var(--code)}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
code,.mono{font-family:ui-monospace,Menlo,monospace;font-size:13px;background:var(--code);padding:1px 5px;border-radius:4px}
.chip{display:inline-block;font-size:12px;font-weight:600;padding:3px 9px;border-radius:999px;margin-right:6px;color:#fff}
.card{background:var(--paper);border:1px solid var(--line);border-left:5px solid var(--line);border-radius:10px;padding:18px 20px;margin:18px 0}
.card header{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:baseline;margin-bottom:8px}
.card header .id{font-family:ui-monospace,Menlo,monospace;font-size:13px;color:var(--ink2)}
.meta{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:6px 18px;font-size:14px;margin:10px 0}
.meta b{color:var(--ink2);font-weight:600}
.guion{display:grid;grid-template-columns:64px 190px 1fr;gap:8px 14px;margin:12px 0;font-size:15.5px}
.guion .t{font-family:ui-monospace,Menlo,monospace;font-size:12.5px;color:var(--ink2);padding-top:3px}
.guion .i{color:var(--ink2);font-size:13.5px;font-style:italic;padding-top:2px}
.guion .x strong{background:var(--gold-soft);padding:0 3px;border-radius:3px}
.pausa{color:var(--pausa);font-size:.85em}.pick{color:var(--pick);background:var(--pick-soft);padding:0 3px;border-radius:3px;font-weight:600}
@media (max-width:640px){.guion{grid-template-columns:1fr}.guion .t{padding-top:8px}}
.prod{font-size:14px;border-top:1px dashed var(--line);margin-top:12px;padding-top:10px}.prod li{margin:3px 0}
details{margin:8px 0}summary{cursor:pointer;font-weight:600;color:var(--ink2);font-size:14px}
.ok{color:var(--pick);font-weight:600}.warn{color:var(--warn);font-weight:600}
.dec{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:14px 18px}.dec li{margin:6px 0}
"""


def esc(t):
    return html.escape(str(t), quote=True)


def rich(t):
    """Texto de guion → HTML: **negritas**, (pausa), ⟦pickups⟧."""
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = t.replace("(pausa larga)", "<span class='pausa'>(pausa larga)</span>").replace("(pausa)", "<span class='pausa'>(pausa)</span>")
    return re.sub(r"⟦(.+?)⟧", r"<span class='pick'>⟦\1⟧</span>", t)


def color_talento(data, codigo):
    t = data["talentos"].get(codigo, {})
    if isinstance(t, dict) and t.get("color"):
        return t["color"]
    return PALETA[list(data["talentos"]).index(codigo) % len(PALETA)]


def _css_talentos(data):
    return "".join(f".chip.t-{esc(c)}{{background:{esc(color_talento(data, c))}}}.card.t-{esc(c)}{{border-left-color:{esc(color_talento(data, c))}}}"
                   for c in data["talentos"])


def _ads_de(data, **filtro):
    return [a for a in data["ads"] if all(a.get(k) == v for k, v in filtro.items())]


def _pickups(data, ad):
    return data["embudos"][ad["embudo"]].get("pickups", [])


def _cabecera(data, disenado, titulo):
    head = (f"<!doctype html><html lang='es'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{esc(titulo)}</title>")
    if disenado:
        return head + f"<style>{CSS}{_css_talentos(data)}</style></head><body><div class='wrap'>"
    return head + "</head><body style='font-family:Arial,sans-serif;font-size:11pt'><div>"


def _resumen(data):
    H = ["<h2 id='resumen'>Resumen de la semana</h2><div class='tw'><table><tr><th>Oferta</th><th class='num'>Anuncios</th>"]
    talentos = list(data["talentos"])
    H.append("".join(f"<th class='num'>{esc(nombre_talento(data, t))}</th>" for t in talentos) + "<th>A dónde lleva</th><th>Métrica a vencer</th></tr>")
    for k, e in data["embudos"].items():
        lst = _ads_de(data, embudo=k)
        c = collections.Counter(a["talento"] for a in lst)
        H.append(f"<tr><td><b>{esc(k)}</b> · {esc(e['nombre'])}</td><td class='num'>{len(lst)}</td>"
                 + "".join(f"<td class='num'>{c.get(t, 0)}</td>" for t in talentos)
                 + f"<td><code>{esc(e['landing'])}</code></td><td>{esc(e['metrica'])}</td></tr>")
    n = len(data["ads"])
    H.append(f"</table></div><p><b>Total: {n} anuncios.</b> Con las tomas B y los pickups por ciudad, pauta recibe {n * 4}+ variantes de una sola sesión.</p>")
    if data.get("decisiones"):
        H.append("<h3>Decisiones que quedan para el dueño</h3><div class='dec'><ol>"
                 + "".join(f"<li><b>{esc(d['pregunta'])}</b> — {esc(d['opciones'])}</li>" for d in data["decisiones"]) + "</ol></div>")
    H.append(f"<details open><summary>Chequeo automático de duración ({data['ppm']} palabras/min + pausas)</summary><div class='tw'><table>"
             "<tr><th>ID</th><th class='num'>Objetivo</th><th class='num'>Palabras</th><th class='num'>Duración real</th><th>Estado</th></tr>")
    for a in data["ads"]:
        cls = "ok" if a["_estado"] == "ok" else "warn"
        H.append(f"<tr><td class='mono'>{esc(a['id'])}</td><td class='num'>{a['duracion']} s</td><td class='num'>{a['_palabras']}</td>"
                 f"<td class='num'>{a['_real']} s</td><td class='{cls}'>{esc(a['_estado'])}</td></tr>")
    H.append("</table></div></details>")
    return H


def _ficha(data, a):
    t = a["talento"]
    H = [f"<div class='card t-{esc(t)}' id='{esc(a['id'])}'><header><span class='id'>{esc(a['id'])}</span><h3>«{esc(a['titulo'])}»</h3>"
         f"<span class='chip t-{esc(t)}'>{esc(nombre_talento(data, t))}</span><span class='mono'>{a['_real']} s · {a['_palabras']} palabras</span></header>"]
    H.append("<div class='meta'>" + "".join(f"<div><b>{lab}</b><br>{esc(a[key])}</div>" for lab, key in
             [("Arquetipo", "arquetipo"), ("Público", "temperatura"), ("Objetivo", "objetivo"), ("Set", "set"), ("Vestuario", "vestuario"), ("Plano", "plano")])
             + f"<div><b>Hipótesis</b><br>{esc(a['hipotesis'])}</div><div><b>Métrica de éxito</b><br>{esc(a['metrica'])}</div><div><b>Archivo</b><br><code>{esc(a['archivo'])}</code></div></div>")
    H.append("<h4>Guion marcado</h4><div class='guion'>" + "".join(
        f"<div class='t'>{esc(tt)} s</div><div class='i'>{esc(i)}</div><div class='x'>{rich(x) if x else '—'}</div>" for tt, i, x in a["_bloques"]) + "</div>")
    H.append("<p><b>Hooks alternos (tomas B):</b> " + " · ".join(f"«{rich(h)}»" for h in a["hooks_alt"]) + "</p>")
    if a.get("pickup"):
        H.append(f"<p><b>Pickup por ciudad:</b> «{rich(a['pickup'])}»</p>")
    H.append("<div class='prod'><b>Producción</b><ul><li><b>Subtítulos clave:</b> "
             + " · ".join(f"<span class='mono'>{esc(c['t'])}</span> «{esc(c['texto'])}»" for c in a["_captions"]) + "</li>"
             + "<li><b>B-roll:</b> " + " | ".join(esc(b) for b in a["broll"]) + "</li>"
             + f"<li><b>Tarjeta:</b> {esc(a['tarjeta'])}</li><li><b>Música:</b> {esc(a['musica'])}</li>"
             + (f"<li><b>Aviso:</b> {esc(a['disclaimer'])}</li>" if a.get("disclaimer") else "")
             + "</ul><b>Copy de Meta</b><ul>" + "".join(f"<li>Texto primario {j}: {esc(p)}</li>" for j, p in enumerate(a["copy"]["primarios"], 1))
             + f"<li>Título: {esc(a['copy']['titulo'])} · Descripción: {esc(a['copy']['descripcion'])} · Botón: {esc(a['copy']['boton'])}</li>"
             + f"<li>URL: <code>{esc(a['copy']['url'])}</code></li></ul></div></div>")
    return H


def _ofertas(data):
    H = []
    for k, e in data["embudos"].items():
        H.append(f"<h2 id='{esc(k)}'>{esc(k)} · {esc(e['nombre'])}</h2><div class='meta'><div><b>A dónde lleva</b><br><code>{esc(e['landing'])}</code></div>"
                 f"<div><b>Objetivo</b><br>{esc(e['objetivo'])}</div><div><b>Métrica a vencer</b><br>{esc(e['metrica'])}</div></div>")
        if e.get("contexto"):
            H.append(f"<p>{esc(e['contexto'])}</p>")
        if e.get("pickups"):
            H.append("<p><b>Ciudades / fechas:</b> " + esc(" · ".join(e["pickups"])) + "</p>")
        for a in _ads_de(data, embudo=k):
            H += _ficha(data, a)
    return H


def _plan(data):
    H = ["<h2 id='plan'>Plan de prueba (cómo se sube)</h2><ul><li><b>Estructura:</b> por oferta, 1 campaña CBO de prueba · 1 conjunto · 3 anuncios. 72 h sin tocar. Ganador = &gt;30 % mejor que el #2.</li>"]
    for k, e in data["embudos"].items():
        pres = e.get("presupuesto", "presupuesto diario = 3 × costo objetivo por resultado")
        H.append(f"<li><b>{esc(k)} · {esc(e['nombre'])}:</b> {esc(pres)} · métrica a vencer: {esc(e['metrica'])}" + (f" · audiencia: {esc(e['audiencia'])}" if e.get("audiencia") else "") + "</li>")
    H.append("<li><b>Copy:</b> cada video lleva sus 3 textos primarios y se duplica el mejor con/sin emojis.</li>"
             "<li><b>Lectura a 72 h:</b> costo por resultado contra la métrica de cada oferta; apagar lo que supere 1.5× el objetivo; ganadores a «iterar al ganador»; registrar en LECCIONES.md.</li></ul>")
    return H


def _anexo_a(data):
    H = ["<h2 id='anexoA'>Anexo A · Guía de edición</h2><p>Maestro 9:16 (1080×1920) + recorte 4:5 (1080×1350). Zona segura: sin texto en los 250 px inferiores ni 180 px superiores. "
         "Subtítulos siempre, palabra por palabra, blancos con borde; la palabra en negritas del guion en el color de énfasis del talento. Máximo 3 insertos de b-roll de ≤2 s, material real "
         "(nunca personas generadas por IA). Música solo como cama bajo −18 dB; nunca en el hook. Export H.264 1080p 30 fps 12–16 Mb/s, AAC 192 kb/s. Miniatura = frame del hook con la frase en grande. "
         "Nombre de archivo exacto + sufijos _H1 _H2 _H3 (hooks alternos) y _Ciudad (versiones por ciudad). Prohibido FINAL / ULTIMO / v2.</p>"]
    for a in data["ads"]:
        t = a["talento"]
        H.append(f"<div class='card t-{esc(t)}'><header><span class='id'>{esc(a['id'])}</span><h4>«{esc(a['titulo'])}»</h4><span class='chip t-{esc(t)}'>{esc(nombre_talento(data, t))}</span>"
                 f"<span class='mono'>{a['_real']} s</span></header><ul class='prod' style='border:0;margin:0;padding-top:0'>"
                 f"<li><b>Archivo:</b> <code>{esc(a['archivo'])}</code></li>"
                 "<li><b>Estructura de cortes:</b> " + " → ".join(f"<span class='mono'>{esc(tt)} s</span> {esc(i.strip('[]'))}" for tt, i, _ in a["_bloques"]) + "</li>"
                 f"<li><b>Plano que recibirás:</b> {esc(a['plano'])}</li>"
                 "<li><b>Subtítulos clave:</b> " + " · ".join(f"<span class='mono'>{esc(c['t'])}</span> «{esc(c['texto'])}»" for c in a["_captions"]) + "</li>"
                 "<li><b>B-roll:</b> " + " | ".join(esc(b) for b in a["broll"]) + f"</li><li><b>Tarjeta:</b> {esc(a['tarjeta'])}</li><li><b>Música:</b> {esc(a['musica'])}</li>"
                 + (f"<li><b>Aviso en pantalla:</b> {esc(a['disclaimer'])}</li>" if a.get("disclaimer") else "")
                 + (f"<li><b>Versiones por ciudad:</b> misma línea de tiempo; se sustituye el pickup «{rich(a['pickup'])}» y la tarjeta. Ciudades: {esc(' · '.join(_pickups(data, a)))}</li>" if a.get("pickup") else "")
                 + "<li><b>Hooks alternos → _H1/_H2/_H3:</b> " + " · ".join(f"«{esc(h)}»" for h in a["hooks_alt"]) + "</li></ul></div>")
    return H


def _anexo_b(data):
    H = ["<h2 id='anexoB'>Anexo B · Guía del talento (solo el guion)</h2><p><b>Cómo leerlo:</b> <strong>negritas</strong> = golpea esa palabra · <span class='pausa'>(pausa)</span> medio segundo · "
         "<span class='pausa'>(pausa larga)</span> un segundo · <i>[intención]</i> es cómo se dice el bloque · <span class='pick'>⟦CIUDAD⟧</span> se graba aparte, una vez por ciudad, seguidas. "
         "Siempre a cámara, frases cortas; si te equivocas, repite la frase desde el principio sin cortar.</p>"]
    for t in data["talentos"]:
        lst = _ads_de(data, talento=t)
        if not lst:
            continue
        H.append(f"<h2>{esc(nombre_talento(data, t))}</h2>")
        for s, grupo in agrupar_por_set(lst).items():
            H.append(f"<h3>Set: {esc(s)}</h3>")
            for a in grupo:
                H.append(f"<div class='card t-{esc(t)}'><header><span class='id'>{esc(a['id'])}</span><h4>«{esc(a['titulo'])}»</h4><span class='mono'>{a['_real']} s · {a['_palabras']} palabras</span></header>"
                         f"<p><i>Vestuario: {esc(a['vestuario'])}.</i></p><div class='guion' style='grid-template-columns:200px 1fr'>"
                         + "".join(f"<div class='i'>{esc(b.get('intencion', ''))}</div><div class='x'>{rich(b['texto']) if b.get('texto') else '—'}</div>" for b in a["guion"])
                         + "</div><p><b>Hooks alternos (di los tres seguidos, a cámara):</b></p><ul>" + "".join(f"<li>«{rich(h)}»</li>" for h in a["hooks_alt"]) + "</ul>"
                         + (f"<p><b>Pickup por ciudad (una vez por ciudad, 2 s de aire):</b> «{rich(a['pickup'])}»<br><span style='font-size:14px'>{esc(' · '.join(_pickups(data, a)))}</span></p>" if a.get("pickup") else "")
                         + "</div>")
    return H


def _anexo_c(data):
    H = ["<h2 id='anexoC'>Anexo C · Hoja de rodaje</h2>"]
    for t in data["talentos"]:
        lst = _ads_de(data, talento=t)
        if not lst:
            continue
        H.append(f"<h3><span class='chip t-{esc(t)}'>{esc(nombre_talento(data, t))}</span> {esc(data['grabacion'])}</h3><div class='tw'><table>"
                 "<tr><th class='num'>#</th><th>Set</th><th>ID</th><th>Título</th><th class='num'>Dur.</th><th>Tomas</th><th>Pickups</th></tr>")
        n = 1
        for s, grupo in agrupar_por_set(lst).items():
            for a in grupo:
                pk = f"{len(_pickups(data, a))} ciudades" if a.get("pickup") else "—"
                H.append(f"<tr><td class='num'>{n}</td><td>{esc(s)}</td><td class='mono'>{esc(a['id'])}</td><td>{esc(a['titulo'])}</td><td class='num'>{a['_real']} s</td><td>A completa · B×3 hooks · C solo CTA</td><td>{pk}</td></tr>")
                n += 1
        H.append("</table></div>")
    H.append("<p><b>Checklist:</b> micrófono de solapa · tono de sala 10 s por set · tarjetas impresas con las líneas de ciudad · utilería del guion · agua · el guion en el prompter sin notas de producción.</p>")
    return H


def build_html(data, disenado=True):
    titulo = f"Anuncios · {data['semana']} · {data['negocio']}"
    H = [_cabecera(data, disenado, titulo),
         f"<div class='eyebrow'>Experto en Ads con IA · semana {esc(data['semana'])}</div><h1>{esc(titulo)}</h1>",
         f"<p class='lead'>{len(data['ads'])} anuncios listos para grabar en una sesión ({esc(data['grabacion'])}). Cada ficha tiene tres capas: la tabla (todos), "
         "el guion marcado (talento) y la producción (cámara y editor). Abajo van los anexos separados para mandar a cada quien.</p>"]
    if disenado:
        H.append("<nav class='top'>" + "".join(f"<a href='#{esc(k)}'>{esc(k)} {esc(e['nombre'].split('·')[0].strip())}</a>" for k, e in data["embudos"].items())
                 + "<a href='#plan'>Plan de prueba</a><a href='#anexoA'>Anexo A · Edición</a><a href='#anexoB'>Anexo B · Talento</a><a href='#anexoC'>Anexo C · Rodaje</a></nav>")
    H += _resumen(data) + _ofertas(data) + _plan(data) + _anexo_a(data) + _anexo_b(data) + _anexo_c(data)
    H.append("</div></body></html>")
    return "\n".join(H)


def partir_anexos(html_plano, data):
    """Corta la versión plana en tres documentos (A edición, B talento, C rodaje) importables a Google Docs o Word."""
    cabeza = html_plano.split("<div>", 1)[0] + "<div>"
    ia, ib, ic = (html_plano.index(f"<h2 id='{x}'>") for x in ("anexoA", "anexoB", "anexoC"))
    fin = html_plano.rindex("</div></body></html>")
    intro = f"<p><i>Experto en Ads con IA · {esc(data['negocio'])} · semana {esc(data['semana'])}.</i></p>"
    cierre = "</div></body></html>"
    return {
        "anexo-A-edicion.html": cabeza + "<h1>Guía de edición</h1>" + intro + html_plano[ia:ib] + cierre,
        "anexo-B-talento.html": cabeza + "<h1>Guía del talento</h1>" + intro + html_plano[ib:ic] + cierre,
        "anexo-C-rodaje.html": cabeza + "<h1>Hoja de rodaje</h1>" + intro + html_plano[ic:fin] + cierre,
    }
