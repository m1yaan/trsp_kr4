from fastapi import FastAPI

from server.api import routes_accounts, routes_auth, routes_demo_errors, routes_products
from server.core.handlers import register_exception_handlers

app = FastAPI(title="КР4 — Петров", version="1.0.0")

register_exception_handlers(app)

app.include_router(routes_products.router)
app.include_router(routes_demo_errors.router)
app.include_router(routes_auth.router)
app.include_router(routes_accounts.router)


@app.get("/health")
def health():
    return {"status": "ok"}
