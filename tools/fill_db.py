"""Заполнение таблицы products (задание 9.1)."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from sqlalchemy import create_engine, text

from server.db import DATABASE_URL

INITIAL_ROWS = [
    {"title": "Клавиатура", "price": 3490.0, "count": 12},
    {"title": "Монитор", "price": 15490.0, "count": 7},
]

DESCRIPTIONS = {
    "Клавиатура": "Механическая клавиатура с подсветкой",
    "Монитор": "27\" IPS, 144 Гц",
}


def insert_initial():
    engine = create_engine(DATABASE_URL)
    with engine.begin() as conn:
        for row in INITIAL_ROWS:
            conn.execute(
                text("INSERT INTO products (title, price, count) VALUES (:title, :price, :count)"),
                row,
            )
    print(f"Вставлено записей: {len(INITIAL_ROWS)}")


def patch_descriptions():
    engine = create_engine(DATABASE_URL)
    with engine.begin() as conn:
        for title, description in DESCRIPTIONS.items():
            conn.execute(
                text("UPDATE products SET description = :d WHERE title = :t"),
                {"d": description, "t": title},
            )
    print("Описания обновлены.")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("step", choices=["after_v1", "after_v2"])
    args = parser.parse_args()
    if args.step == "after_v1":
        insert_initial()
    else:
        patch_descriptions()
