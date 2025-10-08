from core.domain import Category, Transaction
from core.filters import by_category, by_amount_range, flatten_categories, sum_expenses_recursive

def test_by_category():
    t = Transaction("1", "a1", "c1", -100, "2025-10-01", "")
    assert by_category("c1")(t) is True
    assert by_category("c2")(t) is False

def test_by_amount_range():
    t = Transaction("1", "a1", "c1", 500, "2025-10-01", "")
    assert by_amount_range(100, 1000)(t)
    assert not by_amount_range(600, 700)(t)

def test_flatten_categories():
    cats = (
        Category("c1", "Еда", None, "expense"),
        Category("c2", "Фастфуд", "c1", "expense"),
        Category("c3", "Кофе", "c2", "expense"),
    )
    result = flatten_categories(cats, "c1")
    assert len(result) == 2  # подкатегории Фастфуд и Кофе

def test_sum_expenses_recursive():
    cats = (
        Category("c1", "Еда", None, "expense"),
        Category("c2", "Фастфуд", "c1", "expense"),
    )
    trans = (
        Transaction("t1", "a1", "c1", -100, "2025-10-01", ""),
        Transaction("t2", "a1", "c2", -50, "2025-10-01", ""),
        Transaction("t3", "a1", "c2", 200, "2025-10-01", ""),
    )
    total = sum_expenses_recursive(cats, trans, "c1")
    assert total == -150
