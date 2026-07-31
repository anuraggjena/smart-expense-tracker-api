def test_health_check(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_expense_success(client):
    payload = {"title": "Coffee", "amount": 4.5, "category": "Food", "date": "31-07-2026"}
    response = client.post("/expenses", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Coffee"
    assert body["amount"] == 4.5
    assert body["category"] == "FOOD"
    assert body["date"] == "31-07-2026"
    assert "id" in body and body["id"]


def test_create_expense_invalid_amount(client):
    payload = {"title": "Coffee", "amount": 0, "category": "Food", "date": "31-07-2026"}
    response = client.post("/expenses", json=payload)
    assert response.status_code == 422


def test_create_expense_invalid_date(client):
    payload = {"title": "Coffee", "amount": 4.5, "category": "Food", "date": "31-02-2026"}
    response = client.post("/expenses", json=payload)
    assert response.status_code == 422


def test_create_expense_missing_field(client):
    payload = {"title": "Coffee", "amount": 4.5, "category": "Food"}
    response = client.post("/expenses", json=payload)
    assert response.status_code == 422


def test_list_expenses_returns_all(client):
    client.post("/expenses", json={"title": "Coffee", "amount": 4.5, "category": "Food", "date": "31-07-2026"})
    client.post("/expenses", json={"title": "Bus", "amount": 2.0, "category": "Transport", "date": "30-07-2026"})
    response = client.get("/expenses")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_list_expenses_empty(client):
    response = client.get("/expenses")
    assert response.status_code == 200
    assert response.json() == []


def test_filter_expenses_by_category(client):
    client.post("/expenses", json={"title": "Coffee", "amount": 4.5, "category": "Food", "date": "31-07-2026"})
    client.post("/expenses", json={"title": "Bus", "amount": 2.0, "category": "Transport", "date": "30-07-2026"})
    response = client.get("/expenses", params={"category": "Food"})
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["title"] == "Coffee"


def test_filter_expenses_by_category_is_case_insensitive(client):
    client.post("/expenses", json={"title": "Doctor", "amount": 50.0, "category": "Healthcare", "date": "31-07-2026"})
    response = client.get("/expenses", params={"category": "healthcare"})
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["category"] == "HEALTHCARE"


def test_filter_expenses_by_category_no_match(client):
    client.post("/expenses", json={"title": "Coffee", "amount": 4.5, "category": "Food", "date": "31-07-2026"})
    response = client.get("/expenses", params={"category": "Travel"})
    assert response.status_code == 200
    assert response.json() == []


def test_total_overall(client):
    client.post("/expenses", json={"title": "Coffee", "amount": 4.5, "category": "Food", "date": "31-07-2026"})
    client.post("/expenses", json={"title": "Bus", "amount": 2.5, "category": "Transport", "date": "30-07-2026"})
    response = client.get("/expenses/total")
    assert response.status_code == 200
    assert response.json() == {"total": 7.0, "category": None}


def test_total_by_category(client):
    client.post("/expenses", json={"title": "Coffee", "amount": 4.5, "category": "Food", "date": "31-07-2026"})
    client.post("/expenses", json={"title": "Lunch", "amount": 10.0, "category": "Food", "date": "30-07-2026"})
    client.post("/expenses", json={"title": "Bus", "amount": 2.5, "category": "Transport", "date": "30-07-2026"})
    response = client.get("/expenses/total", params={"category": "Food"})
    assert response.status_code == 200
    assert response.json() == {"total": 14.5, "category": "FOOD"}


def test_total_by_category_response_normalizes_lowercase_query(client):
    client.post("/expenses", json={"title": "Doctor", "amount": 50.0, "category": "Healthcare", "date": "31-07-2026"})
    response = client.get("/expenses/total", params={"category": "healthcare"})
    assert response.status_code == 200
    assert response.json() == {"total": 50.0, "category": "HEALTHCARE"}


def test_delete_expense_success(client):
    create_response = client.post(
        "/expenses", json={"title": "Coffee", "amount": 4.5, "category": "Food", "date": "31-07-2026"}
    )
    expense_id = create_response.json()["id"]
    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 204
    list_response = client.get("/expenses")
    assert list_response.json() == []


def test_delete_missing_expense_returns_404(client):
    response = client.delete("/expenses/does-not-exist")
    assert response.status_code == 404
    assert response.json()["detail"] == "Expense not found"
