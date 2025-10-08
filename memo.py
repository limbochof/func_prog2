import time
from functools import lru_cache
from core.domain import Transaction

@lru_cache(maxsize=None)
def forecast_expenses(cat_id: str, trans: tuple[Transaction, ...], period: int) -> int:
    """
    'Дорогая' функция — прогнозирует средние расходы по категории
    за последние N периодов.
    """
    # эмуляция долгого расчёта
    time.sleep(0.5)
    cat_trans = [t.amount for t in trans if t.cat_id == cat_id and t.amount < 0]
    if not cat_trans:
        return 0
    return int(sum(cat_trans) / min(len(cat_trans), period))

def measure_time(func, *args):
    """Измеряет время выполнения функции (в миллисекундах)"""
    start = time.perf_counter()
    result = func(*args)
    elapsed = (time.perf_counter() - start) * 1000
    return result, elapsed
