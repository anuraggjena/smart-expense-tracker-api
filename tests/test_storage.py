from src.models import ExpenseCreate
from src.storage import ExpenseStore


def make_store():
    return ExpenseStore()


def test_add_returns_expense_with_generated_id():
    store = make_store()
    created = store.add(ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-07-2026"))
    assert created.id
    assert created.title == "Coffee"


def test_list_all_returns_all_added_expenses():
    store = make_store()
    store.add(ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-07-2026"))
    store.add(ExpenseCreate(title="Bus ticket", amount=2.0, category="Transport", date="30-07-2026"))
    result = store.list_all()
    assert len(result) == 2


def test_list_all_empty_store_returns_empty_list():
    store = make_store()
    assert store.list_all() == []


def test_list_by_category_filters_correctly():
    store = make_store()
    store.add(ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-07-2026"))
    store.add(ExpenseCreate(title="Bus ticket", amount=2.0, category="Transport", date="30-07-2026"))
    result = store.list_by_category("Food")
    assert len(result) == 1
    assert result[0].title == "Coffee"


def test_list_by_category_no_match_returns_empty_list():
    store = make_store()
    store.add(ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-07-2026"))
    assert store.list_by_category("Travel") == []


def test_list_by_category_is_case_insensitive():
    store = make_store()
    store.add(ExpenseCreate(title="Doctor visit", amount=50.0, category="Healthcare", date="31-07-2026"))
    result = store.list_by_category("healthcare")
    assert len(result) == 1
    assert result[0].category == "HEALTHCARE"


def test_total_by_category_is_case_insensitive():
    store = make_store()
    store.add(ExpenseCreate(title="Doctor visit", amount=50.0, category="Healthcare", date="31-07-2026"))
    store.add(ExpenseCreate(title="Pharmacy", amount=20.0, category="HEALTHCARE", date="30-07-2026"))
    assert store.total(category="healthcare") == 70.0


def test_total_overall_sums_all_amounts():
    store = make_store()
    store.add(ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-07-2026"))
    store.add(ExpenseCreate(title="Bus ticket", amount=2.5, category="Transport", date="30-07-2026"))
    assert store.total() == 7.0


def test_total_by_category_sums_only_matching():
    store = make_store()
    store.add(ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-07-2026"))
    store.add(ExpenseCreate(title="Lunch", amount=10.0, category="Food", date="30-07-2026"))
    store.add(ExpenseCreate(title="Bus ticket", amount=2.5, category="Transport", date="30-07-2026"))
    assert store.total(category="Food") == 14.5


def test_total_empty_store_is_zero():
    store = make_store()
    assert store.total() == 0.0


def test_delete_removes_expense_and_returns_true():
    store = make_store()
    created = store.add(ExpenseCreate(title="Coffee", amount=4.5, category="Food", date="31-07-2026"))
    assert store.delete(created.id) is True
    assert store.list_all() == []


def test_delete_missing_id_returns_false():
    store = make_store()
    assert store.delete("does-not-exist") is False
