# Windows Security Monitor (v2.0.0)

Local Windows 10/11 Security Assessment Agent.

## Quick Start
```bash
pip install fastapi uvicorn pydantic pydantic-settings sqlalchemy httpx pytest pytest-cov ruff mypy bandit pip-audit
python -m uvicorn app.main:app --reload
```
Open Swagger UI at: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Quality Gates
```bash
ruff format --check .
ruff check .
mypy app/
bandit -r app/
pip-audit
pytest --cov=app --cov-report=term-missing
```
