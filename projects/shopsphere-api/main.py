from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="ShopSphere API", version="1.0.0")


class ProductIn(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


class Product(ProductIn):
    id: int


products: dict[int, Product] = {}
next_product_id = 1


@app.get("/")
def health_check():
    return {"status": "ok", "service": "ShopSphere API"}


@app.get("/products", response_model=list[Product])
def list_products():
    return list(products.values())


@app.post("/products", response_model=Product, status_code=201)
def create_product(payload: ProductIn):
    global next_product_id
    product = Product(id=next_product_id, **payload.model_dump())
    products[next_product_id] = product
    next_product_id += 1
    return product


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    product = products.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
