#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el documento de grabación (MD + HTML + anexos A/B/C) desde un anuncios.json.

Uso:
    python3 build_doc.py anuncios.json [--salida CARPETA]

Salida (en la carpeta del JSON, o en --salida):
    ANUNCIOS-<semana>.md · dist/anuncios.html · dist/anexo-A-edicion.html ·
    dist/anexo-B-talento.html · dist/anexo-C-rodaje.html · dist/anuncios.enriquecido.json
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guion as G  # noqa: E402
from render_md import build_md  # noqa: E402
from render_html import build_html, partir_anexos  # noqa: E402

CAMPOS_DOC = ["semana", "negocio", "grabacion", "talentos", "embudos", "ads"]
CAMPOS_EMBUDO = ["nombre", "landing", "objetivo", "metrica"]
CAMPOS_AD = ["id", "embudo", "titulo", "talento", "arquetipo", "temperatura", "objetivo", "duracion",
             "set", "vestuario", "plano", "hipotesis", "metrica", "guion", "hooks_alt", "captions",
             "broll", "tarjeta", "musica", "archivo", "copy"]
CAMPOS_COPY = ["primarios", "titulo", "descripcion", "boton", "url"]


def validar(data):
    """Devuelve la lista de errores (vacía si el documento está completo)."""
    errores = [f"falta el campo «{k}» en el documento" for k in CAMPOS_DOC if k not in data]
    for k, e in data.get("embudos", {}).items():
        errores += [f"oferta {k}: falta «{c}»" for c in CAMPOS_EMBUDO if c not in e]
    for a in data.get("ads", []):
        ident = a.get("id", "(sin id)")
        errores += [f"{ident}: falta «{c}»" for c in CAMPOS_AD if c not in a]
        if a.get("embudo") not in data.get("embudos", {}):
            errores.append(f"{ident}: la oferta «{a.get('embudo')}» no existe en «embudos»")
        if a.get("talento") not in data.get("talentos", {}):
            errores.append(f"{ident}: el talento «{a.get('talento')}» no existe en «talentos»")
        errores += [f"{ident}: copy sin «{c}»" for c in CAMPOS_COPY if c not in a.get("copy", {})]
        if not a.get("guion"):
            errores.append(f"{ident}: guion vacío")
        if not isinstance(a.get("duracion", 0), (int, float)) or a.get("duracion", 0) <= 0:
            errores.append(f"{ident}: «duracion» debe ser un número de segundos > 0")
    return errores


def enriquecer(data):
    """Copia del documento con tiempos calculados por anuncio (no muta la entrada)."""
    ppm = data.get("ppm", G.PPM_DEFAULT)
    ads = []
    for a in data["ads"]:
        real = G.duracion_real(a["guion"], ppm)
        ads.append({
            **a,
            "_real": real,
            "_palabras": G.palabras_guion(a["guion"]),
            "_bloques": G.cronometrar(a["guion"], ppm),
            "_captions": G.reescalar_captions(a["captions"], real, a["duracion"]),
            "_estado": G.estado_duracion(real, a["duracion"]),
        })
    return {**data, "ppm": ppm, "ads": ads}


def escribir(ruta, contenido):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)
    return ruta


def generar(data, carpeta):
    """Escribe todos los archivos y devuelve sus rutas."""
    dist = os.path.join(carpeta, "dist")
    rutas = [escribir(os.path.join(carpeta, f"ANUNCIOS-{data['semana']}.md"), build_md(data)),
             escribir(os.path.join(dist, "anuncios.html"), build_html(data, disenado=True))]
    plano = build_html(data, disenado=False)
    for nombre, html_anexo in partir_anexos(plano, data).items():
        rutas.append(escribir(os.path.join(dist, nombre), html_anexo))
    rutas.append(escribir(os.path.join(dist, "anuncios.enriquecido.json"),
                          json.dumps(data, ensure_ascii=False, indent=1)))
    return rutas


def resumen(data):
    lineas = []
    for a in data["ads"]:
        marca = {"ok": "OK", "recortar": "<-- RECORTAR", "corto": "(corto)"}[a["_estado"]]
        lineas.append(f"{a['id']:<22} objetivo {a['duracion']:>3}s  {a['_palabras']:>4} pal  real {a['_real']:>3}s  {marca}")
    return "\n".join(lineas)


def main(argv=None):
    p = argparse.ArgumentParser(description="Documento de grabación desde anuncios.json")
    p.add_argument("json", help="ruta a anuncios.json")
    p.add_argument("--salida", help="carpeta de salida (por defecto, la del JSON)")
    args = p.parse_args(argv)
    try:
        with open(args.json, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"❌ No pude leer {args.json}: {e}")
        return 2
    errores = validar(data)
    if errores:
        print("❌ El JSON está incompleto. Corrige esto y vuelve a correr:")
        for e in errores:
            print(f"   - {e}")
        return 2
    carpeta = args.salida or os.path.dirname(os.path.abspath(args.json))
    data = enriquecer(data)
    rutas = generar(data, carpeta)
    print(resumen(data))
    print("\nArchivos generados:")
    for r in rutas:
        print(f"   {r}")
    pendientes = [a["id"] for a in data["ads"] if a["_estado"] == "recortar"]
    if pendientes:
        print(f"\n⚠️  Recorta antes de entregar: {', '.join(pendientes)}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
