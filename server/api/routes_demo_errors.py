from fastapi import APIRouter

from server.core.exceptions import CustomExceptionA, CustomExceptionB

router = APIRouter(prefix="/api/demo", tags=["demo-errors"])

_catalog: dict[int, str] = {10: "Клавиатура", 20: "Монитор"}


@router.get("/verify/{amount}")
def verify_amount(amount: int):
    if amount < 0:
        raise CustomExceptionA(f"Число {amount} не может быть отрицательным")
    return {"amount": amount, "ok": True}


@router.get("/catalog/{product_id}")
def read_catalog_item(product_id: int):
    title = _catalog.get(product_id)
    if title is None:
        raise CustomExceptionB(f"Позиция {product_id} отсутствует в каталоге")
    return {"id": product_id, "title": title}
