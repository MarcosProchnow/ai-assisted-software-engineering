"""Confere se os links relativos dos arquivos Markdown apontam para algo que existe."""
import re
import sys

from casos import RAIZ

LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)\s]+)\)")


def main() -> int:
    quebrados = []
    arquivos = [p for p in RAIZ.rglob("*.md") if ".git" not in p.parts and ".venv" not in p.parts]
    for arquivo in arquivos:
        for alvo in LINK.findall(arquivo.read_text(encoding="utf-8")):
            if not (arquivo.parent / alvo.split("#")[0]).exists():
                quebrados.append(f"{arquivo.relative_to(RAIZ)} -> {alvo}")
    for item in quebrados:
        print(f"LINK QUEBRADO: {item}")
    print(f"{len(arquivos)} arquivos Markdown, {len(quebrados)} link(s) quebrado(s).")
    return 1 if quebrados else 0


if __name__ == "__main__":
    sys.exit(main())
