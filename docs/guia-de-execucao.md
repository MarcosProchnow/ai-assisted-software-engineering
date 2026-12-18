# Guia de execução

## Requisitos
- Python 3.10 ou superior
- Git

## Sem instalar pacotes
A partir da raiz:

```sh
python3 tools/run_labs.py
```

```sh
python3 -m unittest discover -s tools/tests
```

```sh
python3 tools/mutation.py
```

```sh
python3 tools/check_links.py
```

## Com pytest (opcional)

```sh
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements-dev.txt && python tools/run_labs.py --runner pytest
```

Cada caso roda na própria pasta, para que os laboratórios continuem independentes.

## Fases futuras
C#, SQL Server, Docker e MCP trarão requisitos próprios, documentados em cada laboratório.
