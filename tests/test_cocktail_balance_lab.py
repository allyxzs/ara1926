import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from cocktail_lab.core import balance, demo_result  # noqa: E402
from cocktail_lab.grafico import grafico_svg  # noqa: E402
from cocktail_lab.server import make_server  # noqa: E402
from cocktail_lab.web import PAGE_HTML  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_is_balanced_with_dilution(self):
        d = demo_result()
        self.assertEqual(d["verdict"], "balanced")
        self.assertEqual(d["volumeMl"], 100.0)
        self.assertEqual(d["dilutionWaterMl"], 30.0)
        self.assertAlmostEqual(d["finalAbv"], 20.0, places=1)
        self.assertEqual(len(d["items"]), 4)

    def test_sweet_recipe_tips_sweet(self):
        d = balance({"method": "built", "ingredients": [
            {"name": "rum", "ml": 50, "abv": 40, "sweet": 2, "sour": 0, "bitter": 0},
            {"name": "syrup", "ml": 30, "abv": 0, "sweet": 10, "sour": 0, "bitter": 0}]})
        self.assertEqual(d["verdict"], "sweet")
        self.assertIn("citrus", d["tip"])

    def test_sour_recipe_tips_sour(self):
        d = balance({"method": "shaken", "ingredients": [
            {"name": "gin", "ml": 50, "abv": 40, "sweet": 0, "sour": 0, "bitter": 2},
            {"name": "lemon", "ml": 40, "abv": 0, "sweet": 0, "sour": 10, "bitter": 0}]})
        self.assertEqual(d["verdict"], "sour")

    def test_undiluted_spirit_is_strong(self):
        d = balance({"method": "built", "ingredients": [
            {"name": "vodka", "ml": 90, "abv": 40, "sweet": 0, "sour": 0, "bitter": 0},
            {"name": "lemon", "ml": 10, "abv": 0, "sweet": 0, "sour": 9, "bitter": 0}]})
        self.assertEqual(d["verdict"], "strong")

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            balance({"method": "blended", "ingredients": [{"name": "x", "ml": 10}]})
        with self.assertRaises(ValueError):
            balance({"method": "shaken", "ingredients": []})

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("Sweet", grafico_svg())


class I18nTest(unittest.TestCase):
    def test_selector_and_dictionaries(self):
        for frag in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "ara1926-lang"):
            self.assertIn(frag, PAGE_HTML)
        seg = PAGE_HTML.split("const I18N=")[1].split(";\nlet lang")[0]
        dicts = json.loads(seg)
        keys = sorted(dicts["en"])
        self.assertEqual(sorted(dicts["pt"]), keys)
        self.assertEqual(sorted(dicts["es"]), keys)
        self.assertGreaterEqual(len(keys), 15)

    def test_readmes_cross_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg"):
                self.assertIn(link, txt, name + " missing " + link)


class ServerTest(unittest.TestCase):
    def test_health_demo_and_post(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen("http://127.0.0.1:%d/api/health" % port) as r:
                health = json.loads(r.read())
            self.assertEqual(health, {"ok": True, "agente": "ara1926", "porta": 19260})
            with urllib.request.urlopen("http://127.0.0.1:%d/api/demo" % port) as r:
                demo = json.loads(r.read())
            self.assertTrue(demo["items"])
            body = json.dumps({"method": "stirred", "ingredients": [
                {"name": "gin", "ml": 60, "abv": 40, "sweet": 1, "sour": 0, "bitter": 2},
                {"name": "dry vermouth", "ml": 15, "abv": 18, "sweet": 3, "sour": 2, "bitter": 3}]}).encode()
            req = urllib.request.Request("http://127.0.0.1:%d/api/balance" % port,
                                         data=body, headers={"content-type": "application/json"})
            with urllib.request.urlopen(req) as r:
                posted = json.loads(r.read())
            self.assertIn(posted["verdict"], ("balanced", "sweet", "sour", "strong"))
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
