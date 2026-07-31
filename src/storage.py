from datetime import datetime

from src.models import Expense, ExpenseCreate, normalize_category


class ExpenseStore:
    def __init__(self) -> None:
        self._expenses: dict[str, Expense] = {}

    def add(self, expense_create: ExpenseCreate) -> Expense:
        expense = Expense(**expense_create.model_dump())
        self._expenses[expense.id] = expense
        return expense

    def list_all(self) -> list[Expense]:
        return self._sorted(self._expenses.values())

    def list_by_category(self, category: str) -> list[Expense]:
        normalized = normalize_category(category)
        return self._sorted(e for e in self._expenses.values() if e.category == normalized)

    def delete(self, expense_id: str) -> bool:
        return self._expenses.pop(expense_id, None) is not None

    def total(self, category: str | None = None) -> float:
        expenses = self.list_by_category(category) if category is not None else self.list_all()
        return sum(e.amount for e in expenses)

    @staticmethod
    def _sorted(expenses) -> list[Expense]:
        return sorted(expenses, key=lambda e: datetime.strptime(e.date, "%d-%m-%Y"), reverse=True)