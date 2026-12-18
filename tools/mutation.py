"""Reintroduz defeitos conhecidos em cópias de cada caso e exige que os testes falhem.

Cada caso declara seus defeitos em mutantes.json. Os arquivos originais não são alterados.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from casos import listar


def testes_passam(pasta: Path) -> bool:
    comando = [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"]
    return subprocess.run(comando, cwd=pasta, capture_output=True).returncode == 0


def avaliar(caso: Path) -> list[str]:
    """Devolve os problemas do caso. Lista vazia significa que todo defeito foi detectado."""
    config = json.loads((caso / "mutantes.json").read_text(encoding="utf-8"))
    if not testes_passam(caso):
        return ["os testes já falham sem nenhum defeito"]
    original = (caso / config["arquivo"]).read_text(encoding="utf-8")
    problemas = []
    for mutante in config["mutantes"]:
        nome = mutante["nome"]
        if original.count(mutante["de"]) != 1:
            problemas.append(f"{nome}: o trecho original precisa aparecer exatamente uma vez")
            continue
        alterado = original.replace(mutante["de"], mutante["para"])
        try:
            compile(alterado, config["arquivo"], "exec")
        except SyntaxError:
            problemas.append(f"{nome}: o defeito gera erro de sintaxe")
            continue
        with tempfile.TemporaryDirectory() as temporaria:
            copia = Path(temporaria) / "caso"
            shutil.copytree(caso, copia, ignore=shutil.ignore_patterns("__pycache__"))
            (copia / config["arquivo"]).write_text(alterado, encoding="utf-8")
            sobreviveu = testes_passam(copia)
        print(f"  {'SOBREVIVEU' if sobreviveu else 'detectado '}  {nome}")
        if sobreviveu:
            problemas.append(f"{nome}: nenhum teste falhou")
    return problemas


def main() -> int:
    casos = [c for c in listar() if (c / "mutantes.json").exists()]
    if not casos:
        print("Nenhum mutantes.json encontrado.")
        return 1
    problemas = []
    for caso in casos:
        print(f"== {caso.name}")
        problemas += [f"{caso.name}: {p}" for p in avaliar(caso)]
    for problema in problemas:
        print(f"PROBLEMA: {problema}")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
