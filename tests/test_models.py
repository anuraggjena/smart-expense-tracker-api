import pytest
from pydantic import ValidationError

from src.models import ExpenseCreate


def test_valid_expense_create():
    e = ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-07-2026")
    assert e.title == "Coffee"
    assert e.amount == 4.5
    assert e.category == "FOOD"
    assert e.date == "31-07-2026"


def test_amount_must_be_positive():
    with pytest.raises(ValidationError):
        ExpenseCreate(title="Coffee", amount=0, category="Food", date="31-07-2026")


def test_amount_rejects_negative():
    with pytest.raises(ValidationError):
        ExpenseCreate(title="Coffee", amount=-5, category="Food", date="31-07-2026")


def test_title_must_be_non_empty():
    with pytest.raises(ValidationError):
        ExpenseCreate(title="   ", amount=4.5, category="Food", date="31-07-2026")


def test_category_must_be_non_empty():
    with pytest.raises(ValidationError):
        ExpenseCreate(title="Coffee", amount=4.5, category="  ", date="31-07-2026")


def test_date_rejects_malformed_string():
    with pytest.raises(ValidationError):
        ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="2026-07-31")


def test_date_rejects_impossible_calendar_date():
    with pytest.raises(ValidationError):
        ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-02-2026")
