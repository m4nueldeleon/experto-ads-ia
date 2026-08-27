# -*- coding: utf-8 -*-
"""Cálculo de tiempos del guion marcado: palabras, pausas, duración real y reescalado de subtítulos.

Funciones puras: no mutan la entrada. Se usan desde build_doc.py y se prueban en test_build.py.
"""
import re

PPM_DEFAULT = 155      # palabras por minuto en español hablado para anuncio
PAUSA = 0.5            # segundos que suma cada «(pausa)»
PAUSA_LARGA = 1.0      # segundos que suma cada «(pausa larga)»
BLOQUE_VACIO = 5.0     # un bloque sin texto (acción, demo, audio) se estima en 5 s
TOLERANCIA = 0.15      # ±15 % sobre la duración objetivo se considera OK
HOLGURA = 2            # segundos extra de holgura antes de marcar «recortar» o «corto»

_MARCAS = re.compile(r"\(pausa[^)]*\)|\*\*|⟦|⟧|/")


def limpiar(texto):
    """Quita marcas de dirección (pausas, negritas, pickups, cortes) para contar solo palabras habladas."""
    return _MARCAS.sub(" ", texto or "")


def palabras(texto):
    return len(limpiar(texto).split())


def segundos_bloque(texto, ppm=PPM_DEFAULT):
    """Duración estimada de un bloque: palabras a `ppm` + pausas marcadas."""
    if not texto:
        return BLOQUE_VACIO
    largas = texto.count("(pausa larga)")
    cortas = texto.count("(pausa)")
    return palabras(texto) / ppm * 60 + largas * PAUSA_LARGA + cortas * PAUSA


def cronometrar(guion, ppm=PPM_DEFAULT):
    """Devuelve [(«inicio-fin», intención, texto)] acumulando la duración de cada bloque."""
    salida, actual = [], 0.0
    for bloque in guion:
        texto = bloque.get("texto", "")
        dur = segundos_bloque(texto, ppm)
        salida.append((f"{round(actual)}-{round(actual + dur)}", bloque.get("intencion", ""), texto))
        actual += dur
    return salida


def duracion_real(guion, ppm=PPM_DEFAULT):
    return int(round(sum(segundos_bloque(b.get("texto", ""), ppm) for b in guion)))


def palabras_guion(guion):
    return sum(palabras(b.get("texto", "")) for b in guion)


def _a_segundos(marca):
    minutos, segundos = marca.split(":")
    return int(minutos) * 60 + int(segundos)


def _a_marca(segundos):
    return f"{segundos // 60}:{segundos % 60:02d}"


def reescalar_captions(captions, real, objetivo):
    """Reubica los subtítulos clave (escritos sobre la duración objetivo) a la duración real."""
    factor = real / max(objetivo, 1)
    return [{"t": _a_marca(int(round(_a_segundos(c["t"]) * factor))), "texto": c["texto"]} for c in captions]


def estado_duracion(real, objetivo):
    """'ok' | 'recortar' | 'corto' comparando la duración real contra la objetivo con tolerancia."""
    if real > objetivo * (1 + TOLERANCIA) + HOLGURA:
        return "recortar"
    if real < objetivo * (1 - TOLERANCIA) - HOLGURA:
        return "corto"
    return "ok"
