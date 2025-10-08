from datetime import datetime
from core.domain import Category, Transaction

# --- Фильтры (замыкания) ---

def by_category(cat_id: str):
    """Фильтрует транзакции по категории"""
    return lambda t: t.cat_id == cat_id

def by_date_range(start: str, end: str):
    """Фильтрует транзакции по диапазону дат"""
    start_dt = datetime.fromisoformat(start)
    end_dt = datetime.fromisoformat(end)
    return lambda t: start_dt <= datetime.fromisoformat(t.ts) <= end_dt

def by_amount_range(min_val: int, max_val: int):
    """Фильтрует транзакции по сумме"""
    return lambda t: min_val <= t.amount <= max_val


# --- Рекурсия для категорий ---

def flatten_categories(cats: tuple[Category, ...], root: str) -> tuple[Category, ...]:
    """Рекурсивно возвращает все подкатегории"""
    result = tuple(c for c in cats if c.parent_id == root)
    for c in result:
        result += flatten_categories(cats, c.id)
    return result

def sum_expenses_recursive(cats: tuple[Category, ...], trans: tuple[Transaction, ...], root_id: str) -> int:
    """Считает общие расходы по категории и всем её подкатегориям"""
    subcats = flatten_categories(cats, root_id)
    cat_ids = {root_id, *[c.id for c in subcats]}
    return sum(t.amount for t in trans if t.cat_id in cat_ids and t.amount < 0)
