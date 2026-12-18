import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from mutation import avaliar  # noqa: E402


class TestMutation(unittest.TestCase):
    def avaliar_caso(self, teste: str, de: str = "n > 0", para: str = "n >= 0") -> list[str]:
        with tempfile.TemporaryDirectory() as pasta:
            caso = Path(pasta)
            (caso / "tests").mkdir()
            (caso / "codigo.py").write_text("def positivo(n):\n    return n > 0\n")
            (caso / "tests" / "test_codigo.py").write_text(
                "import unittest\nfrom codigo import positivo\n\n"
                "class T(unittest.TestCase):\n    def test_caso(self):\n"
                f"        {teste}\n"
            )
            config = {"arquivo": "codigo.py", "mutantes": [{"nome": "m", "de": de, "para": para}]}
            (caso / "mutantes.json").write_text(json.dumps(config))
            with redirect_stdout(StringIO()):
                return avaliar(caso)

    def test_teste_de_fronteira_detecta_o_defeito(self):
        self.assertEqual(self.avaliar_caso("self.assertFalse(positivo(0))"), [])

    def test_teste_superficial_deixa_o_defeito_sobreviver(self):
        self.assertEqual(self.avaliar_caso("self.assertTrue(positivo(5))"), ["m: nenhum teste falhou"])

    def test_recusa_trecho_inexistente(self):
        problemas = self.avaliar_caso("self.assertFalse(positivo(0))", de="n < 0")
        self.assertEqual(len(problemas), 1)

    def test_erro_de_sintaxe_nao_conta_como_detectado(self):
        problemas = self.avaliar_caso("self.assertFalse(positivo(0))", para="n >")
        self.assertEqual(problemas, ["m: o defeito gera erro de sintaxe"])

    def test_recusa_base_que_ja_falha(self):
        problemas = self.avaliar_caso("self.assertTrue(positivo(0))")
        self.assertEqual(problemas, ["os testes já falham sem nenhum defeito"])


if __name__ == "__main__":
    unittest.main()
