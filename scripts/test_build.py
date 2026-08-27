# -*- coding: utf-8 -*-
"""Pruebas del generador. Correr: python3 -m unittest scripts/test_build.py -v"""
import copy
import json
import os
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import guion as G  # noqa: E402
import build_doc as B  # noqa: E402
from render_html import build_html, partir_anexos  # noqa: E402

EJEMPLO = os.path.join(os.path.dirname(AQUI), "ejemplos", "anuncios.json")


def cargar_ejemplo():
    with open(EJEMPLO, encoding="utf-8") as f:
        return json.load(f)


class TestGuion(unittest.TestCase):
    def test_palabras_ignora_marcas(self):
        self.assertEqual(G.palabras("Eso **no** es una empresa. (pausa) / ⟦CIUDAD⟧"), 6)

    def test_segundos_bloque_suma_pausas(self):
        base = G.segundos_bloque("uno dos tres")
        self.assertAlmostEqual(G.segundos_bloque("uno dos tres (pausa)"), base + G.PAUSA)
        self.assertAlmostEqual(G.segundos_bloque("uno dos tres (pausa larga)"), base + G.PAUSA_LARGA)

    def test_bloque_vacio_es_accion(self):
        self.assertEqual(G.segundos_bloque(""), G.BLOQUE_VACIO)

    def test_cronometrar_acumula(self):
        bloques = G.cronometrar([{"intencion": "[a]", "texto": " ".join(["x"] * 155)},
                                 {"intencion": "[b]", "texto": " ".join(["x"] * 31)}])
        self.assertEqual(bloques[0][0], "0-60")
        self.assertEqual(bloques[1][0], "60-72")
        self.assertEqual(bloques[1][1], "[b]")

    def test_reescalar_captions(self):
        res = G.reescalar_captions([{"t": "0:10", "texto": "A"}, {"t": "1:00", "texto": "B"}], real=30, objetivo=60)
        self.assertEqual([c["t"] for c in res], ["0:05", "0:30"])

    def test_estado_duracion(self):
        self.assertEqual(G.estado_duracion(35, 35), "ok")
        self.assertEqual(G.estado_duracion(50, 35), "recortar")
        self.assertEqual(G.estado_duracion(20, 35), "corto")


class TestValidacion(unittest.TestCase):
    def test_ejemplo_valido(self):
        self.assertEqual(B.validar(cargar_ejemplo()), [])

    def test_detecta_campos_faltantes(self):
        data = cargar_ejemplo()
        roto = {**data, "ads": [{k: v for k, v in data["ads"][0].items() if k != "hipotesis"}]}
        errores = B.validar(roto)
        self.assertTrue(any("hipotesis" in e for e in errores))

    def test_detecta_oferta_y_talento_inexistentes(self):
        data = cargar_ejemplo()
        roto = {**data, "ads": [{**data["ads"][0], "embudo": "ZZ", "talento": "NADIE"}]}
        errores = B.validar(roto)
        self.assertTrue(any("ZZ" in e for e in errores))
        self.assertTrue(any("NADIE" in e for e in errores))

    def test_enriquecer_no_muta(self):
        data = cargar_ejemplo()
        antes = copy.deepcopy(data)
        enriquecido = B.enriquecer(data)
        self.assertEqual(data, antes)
        self.assertIn("_real", enriquecido["ads"][0])
        self.assertNotIn("_real", data["ads"][0])


class TestGeneracion(unittest.TestCase):
    def test_genera_todos_los_archivos(self):
        data = B.enriquecer(cargar_ejemplo())
        with tempfile.TemporaryDirectory() as tmp:
            rutas = B.generar(data, tmp)
            nombres = sorted(os.path.basename(r) for r in rutas)
            self.assertEqual(nombres, sorted([f"ANUNCIOS-{data['semana']}.md", "anuncios.html", "anexo-A-edicion.html",
                                              "anexo-B-talento.html", "anexo-C-rodaje.html", "anuncios.enriquecido.json"]))
            with open(os.path.join(tmp, f"ANUNCIOS-{data['semana']}.md"), encoding="utf-8") as f:
                md = f.read()
            for seccion in ["## Resumen de la semana", "## Plan de prueba", "## Anexo A", "## Anexo B", "## Anexo C"]:
                self.assertIn(seccion, md)
            for a in data["ads"]:
                self.assertIn(a["id"], md)

    def test_anexos_se_parten_bien(self):
        data = B.enriquecer(cargar_ejemplo())
        anexos = partir_anexos(build_html(data, disenado=False), data)
        self.assertIn("Anexo A", anexos["anexo-A-edicion.html"])
        self.assertNotIn("Anexo B", anexos["anexo-A-edicion.html"])
        self.assertIn("Anexo B", anexos["anexo-B-talento.html"])
        self.assertNotIn("Anexo C", anexos["anexo-B-talento.html"])
        self.assertIn("Anexo C", anexos["anexo-C-rodaje.html"])
        for h in anexos.values():
            self.assertTrue(h.startswith("<!doctype html>") and h.endswith("</div></body></html>"))

    def test_html_escapa_y_marca(self):
        data = B.enriquecer(cargar_ejemplo())
        html_out = build_html(data, disenado=True)
        self.assertIn("<strong>", html_out)
        self.assertIn("class='pick'", html_out)
        self.assertNotIn("<script", html_out)

    def test_main_devuelve_cero_con_ejemplo(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(B.main([EJEMPLO, "--salida", tmp]), 0)

    def test_main_falla_con_json_incompleto(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = os.path.join(tmp, "malo.json")
            with open(ruta, "w", encoding="utf-8") as f:
                json.dump({"semana": "x"}, f)
            self.assertEqual(B.main([ruta]), 2)


if __name__ == "__main__":
    unittest.main()
