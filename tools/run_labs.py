"""Executa os testes de cada caso isoladamente, a partir da pasta do caso."""
import argparse
import subprocess
import sys

from casos import RAIZ, listar


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runner", choices=["unittest", "pytest"], default="unittest")
    runner = parser.parse_args().runner
    comando = [sys.executable, "-B", "-m", runner]
    comando += ["discover", "-s", "tests", "-v"] if runner == "unittest" else ["-v", "-p", "no:cacheprovider"]

    casos = listar()
    if not casos:
        print("Nenhum caso encontrado.")
        return 1
    falhas = []
    for caso in casos:
        print(f"== {caso.relative_to(RAIZ)}", flush=True)
        if subprocess.run(comando, cwd=caso).returncode != 0:
            falhas.append(caso.relative_to(RAIZ))
    print(f"{len(casos)} caso(s), {len(falhas)} com falha.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
