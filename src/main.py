from fastapi import Depends, FastAPI, HTTPException, status

from src.models import Expense, ExpenseCreate, TotalResponse, normalize_category
from src.storage import ExpenseStore

app = FastAPI(title="Smart Expense Tracker API")

_store = ExpenseStore()


def get_store() -> ExpenseStore:
    return _store


@app.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/expenses", response_model=Expense, status_code=status.HTTP_201_CREATED)
def create_expense(expense: ExpenseCreate, store: ExpenseStore = Depends(get_store)) -> Expense:
    return store.add(expense)


@app.get("/expenses/total", response_model=TotalResponse)
def get_total(category: str | None = None, store: ExpenseStore = Depends(get_store)) -> TotalResponse:
    normalized_category = normalize_category(category) if category is not None else None
    return TotalResponse(total=store.total(category), category=normalized_category)


@app.get("/expenses", response_model=list[Expense])
def list_expenses(category: str | None = None, store: ExpenseStore = Depends(get_store)) -> list[Expense]:
    if category is not None:
        return store.list_by_category(category)
    return store.list_all()


@app.delete("/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: str, store: ExpenseStore = Depends(get_store)) -> None:
    if not store.delete(expense_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
