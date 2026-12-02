# Contexto do projeto

API em FastAPI + PostgreSQL. Python 3.12.

# Comandos

- Instalar: `python -m venv .venv && .venv/bin/pip install -r requirements.txt`

- Testes: `.venv/bin/pytest -q`

- Lint: `.venv/bin/ruff check . && .venv/bin/ruff format --check .`

# Regras

- Toda feature nova precisa de testes em `tests/`.

- Nunca editar `main` diretamente; trabalhe só na branch do worktree.

- Não alterar migrations existentes; criar uma nova.

- Não commitar `.env` nem segredos. Nunca ler, criar ou commitar arquivos `.env*`. Use `.env.example` com valores falsos.

- Antes de dizer que terminou: rodar testes e lint e mostrar o resultado.

# Definição de pronto

Testes passando, lint limpo, diff pequeno e focado na tarefa.