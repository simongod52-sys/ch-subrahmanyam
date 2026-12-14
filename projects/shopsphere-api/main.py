import os
import sqlite3
from contextlib import closing
from pathlib import Path

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

DB_PATH = Path(os.getenv("SHOPSPHERE_DB", "shopsphere.db"))
app = FastAPI(title="ShopSphere API", version="1.0.0")


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


class Product(ProductCreate):
    id: int


class OrderCreate(BaseModel):
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0)


class Order(BaseModel):
    id: int
    product_id: int
    product_name: str
    quantity: int
    total_price: float


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with closing(connect()) as db:
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL CHECK(price > 0),
                stock INTEGER NOT NULL CHECK(stock >= 0)
            );
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                product_name TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK(quantity > 0),
                total_price REAL NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        db.commit()


def product_from_row(row: sqlite3.Row) -> Product:
    return Product(id=row["id"], name=row["name"], price=row["price"], stock=row["stock"])


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "ShopSphere API"}


@app.get("/products", response_model=list[Product], tags=["Products"])
def list_products():
    with closing(connect()) as db:
        rows = db.execute("SELECT * FROM products ORDER BY id").fetchall()
    return [product_from_row(row) for row in rows]


@app.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED, tags=["Products"])
def create_product(payload: ProductCreate):
    with closing(connect()) as db:
        cursor = db.execute(
            "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
            (payload.name, payload.price, payload.stock),
        )
        db.commit()
        row = db.execute("SELECT * FROM products WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return product_from_row(row)


@app.get("/products/{product_id}", response_model=Product, tags=["Products"])
def get_product(product_id: int):
    with closing(connect()) as db:
        row = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product_from_row(row)


@app.post("/orders", response_model=Order, status_code=status.HTTP_201_CREATED, tags=["Orders"])
def create_order(payload: OrderCreate):
    with closing(connect()) as db:
        try:
            db.execute("BEGIN IMMEDIATE")
            product = db.execute(
                "SELECT * FROM products WHERE id = ?", (payload.product_id,)
            ).fetchone()
            if product is None:
                raise HTTPException(status_code=404, detail="Product not found")
            if product["stock"] < payload.quantity:
                raise HTTPException(status_code=409, detail="Insufficient stock")
            total = round(product["price"] * payload.quantity, 2)
            db.execute(
                "UPDATE products SET stock = stock - ? WHERE id = ?",
                (payload.quantity, payload.product_id),
            )
            cursor = db.execute(
                """INSERT INTO orders (product_id, product_name, quantity, total_price)
                   VALUES (?, ?, ?, ?)""",
                (product["id"], product["name"], payload.quantity, total),
            )
            db.commit()
            return Order(
                id=cursor.lastrowid,
                product_id=product["id"],
                product_name=product["name"],
                quantity=payload.quantity,
                total_price=total,
            )
        except Exception:
            db.rollback()
            raise


@app.get("/orders", response_model=list[Order], tags=["Orders"])
def list_orders():
    with closing(connect()) as db:
        rows = db.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
    return [
        Order(
            id=row["id"],
            product_id=row["product_id"],
            product_name=row["product_name"],
            quantity=row["quantity"],
            total_price=row["total_price"],
        )
        for row in rows
    ]


init_db()
