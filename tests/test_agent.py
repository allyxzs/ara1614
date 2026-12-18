import json, os, sys, unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ara1614_lab.core import DEFAULTS, calculate, demo_values, grafico_svg
from ara1614_lab.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class TestAgent(unittest.TestCase):
    def test_demo_known(self): self.assertAlmostEqual(demo_values()[0],42.6852045863,places=6)
    def test_validation(self):
        with self.assertRaises(ValueError): calculate([-99999]+DEFAULTS[1:])
    def test_chart_deterministic(self): self.assertEqual(grafico_svg(),grafico_svg())
    def test_trilingual(self):
        for x in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage"): self.assertIn(x,PAGE)
        start=PAGE.index("const I18N = ")+13; end=PAGE.index(";\n",start)
        d=json.loads(PAGE[start:end])
        self.assertEqual(sorted(d["en"]),sorted(d["pt"])); self.assertEqual(sorted(d["en"]),sorted(d["es"]))
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            with open(os.path.join(ROOT,f),encoding="utf-8") as fh: t=fh.read()
            self.assertIn("README.pt-BR.md",t); self.assertIn("README.es.md",t)
if __name__=="__main__": unittest.main()
