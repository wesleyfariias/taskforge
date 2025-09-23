# TaskForge — FastAPI + SQLAlchemy To‑Do API

Um projetinho 100% funcional para você evoluir em Python no estilo "time de desenvolvimento".  
Stack: **FastAPI**, **SQLAlchemy**, **SQLite**, **Pytest**.

## Rodando local

1) Crie e ative um ambiente virtual (Windows PowerShell):
```ps1
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
No Linux/macOS:
```bash
python -m venv .venv
source .venv/bin/activate
```

2) Instale as dependências:
```bash
pip install -r requirements.txt
```

3) Suba a API em modo dev:
```bash
uvicorn taskforge.main:app --reload
```

A API ficará em: http://127.0.0.1:8000  
Docs interativas: http://127.0.0.1:8000/docs

4) (Opcional) Popular com dados de exemplo:
```bash
python -m taskforge.seed
```

5) Rode os testes:
```bash
pytest -q
```

## Endpoints iniciais

- `GET /health` — status simples
- `GET /tasks` — lista todas as tasks
- `POST /tasks` — cria uma task (`title`, `description?`)
- `PATCH /tasks/{task_id}/complete` — marca como concluída
- `DELETE /tasks/{task_id}` — remove

## Estrutura

```
taskforge/
  __init__.py
  main.py        # app FastAPI + rotas
  db.py          # engine, sessão e Base
  models.py      # SQLAlchemy models
  schemas.py     # Pydantic schemas
  seed.py        # popular a base com dados
tests/
  test_tasks.py  # testes iniciais
```

## Próximos passos
As tasks do "tech lead" virão na conversa do ChatGPT. ;)
