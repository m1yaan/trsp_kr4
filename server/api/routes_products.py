from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from server.db import get_session
from server.models.product import Product

router = APIRouter(prefix="/api/products", tags=["products"])


@router.get("")
def fetch_products(db: Session = Depends(get_session)):
    rows = db.query(Product).all()
    return [
        {
            "id": row.id,
            "title": row.title,
            "price": row.price,
            "count": row.count,
            "description": row.description,
        }
        for row in rows
    ]
