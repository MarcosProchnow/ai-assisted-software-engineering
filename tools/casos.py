"""Localiza os casos executáveis: pastas sob labs/ que têm um diretório tests/."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def listar(labs: Path = RAIZ / "labs") -> list[Path]:
    return sorted(p.parent for p in labs.rglob("tests") if p.is_dir())
