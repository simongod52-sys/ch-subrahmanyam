# ShopSphere – E-commerce REST API

**Role focus:** Junior Python Software Developer  
**Stack:** Python, FastAPI, SQLite, Pydantic, pytest

## Business problem
A small online store needs a simple backend to manage products and customer orders.

## Features
- List and create products
- Retrieve a product by ID
- Create customer orders
- Validate incoming data
- Interactive API documentation at `/docs`

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs.

## Suggested next improvements
Add authentication, PostgreSQL, inventory checks, automated tests, Docker, and deployment.
