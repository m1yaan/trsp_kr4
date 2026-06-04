Петров М. В. контрольная работа №4

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Миграции (9.1)

```bash
alembic upgrade kr4_v1
python tools/fill_db.py after_v1
alembic upgrade head
python tools/fill_db.py after_v2
```

## Запуск

```bash
uvicorn server.main:app --reload
```

Документация: http://127.0.0.1:8000/docs

## Проверка

```bash
pytest -v
```

Примеры:

- товары: `GET /api/products`
- ошибки: `GET /api/demo/verify/-1`, `GET /api/demo/catalog/99`
- регистрация: `POST /api/auth/signup`
- аккаунты: `POST /api/accounts`, `GET /api/accounts/1`, `DELETE /api/accounts/1`
