import main
from fastapi.testclient import TestClient


def test_product_order_flow(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DB_PATH", tmp_path / "test.db")
    main.init_db()
    client = TestClient(main.app)

    created = client.post(
        "/products", json={"name": "Keyboard", "price": 1200, "stock": 5}
    )
    assert created.status_code == 201
    product_id = created.json()["id"]

    order = client.post(
        "/orders", json={"product_id": product_id, "quantity": 2}
    )
    assert order.status_code == 201
    assert order.json()["total_price"] == 2400

    product = client.get(f"/products/{product_id}")
    assert product.status_code == 200
    assert product.json()["stock"] == 3


def test_reject_order_for_insufficient_stock(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DB_PATH", tmp_path / "test.db")
    main.init_db()
    client = TestClient(main.app)
    product = client.post(
        "/products", json={"name": "Mouse", "price": 500, "stock": 1}
    ).json()

    response = client.post(
        "/orders", json={"product_id": product["id"], "quantity": 2}
    )
    assert response.status_code == 409


def test_missing_product_returns_404(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DB_PATH", tmp_path / "test.db")
    main.init_db()
    client = TestClient(main.app)
    assert client.get("/products/999").status_code == 404
