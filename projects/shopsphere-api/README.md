# ShopSphere – E-commerce REST API

**Portfolio role:** Junior Python Software Developer  
**Stack:** Python 3.10+, FastAPI, SQLite, Pydantic, pytest

A runnable backend API for a small shop. Products and orders are stored in SQLite, so data remains after the server restarts.

## Features
- Create, list, and retrieve products
- Create orders and automatically reduce product stock
- Reject orders for missing products or insufficient stock
- SQLite persistence and input validation
- Interactive API documentation at `/docs`

## Run on Windows (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

## Run on macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open **http://127.0.0.1:8000/docs** and try the endpoints. The SQLite file `shopsphere.db` is created automatically.

## Example workflow
1. Use `POST /products` with `{"name":"Keyboard","price":1200,"stock":10}`.
2. Use `GET /products` to see the product and its generated ID.
3. Use `POST /orders` with `{"product_id":1,"quantity":2}`.
4. Use `GET /products/1` to confirm stock decreased.
5. Use `GET /orders` to view saved orders.

## Run tests
```bash
python -m pytest -q
```

Tests use a temporary database and do not modify your normal local shop database.
