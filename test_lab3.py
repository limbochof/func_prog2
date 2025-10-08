import time
from core.domain import Transaction
from core.memo import forecast_expenses, measure_time

def test_forecast_expenses_basic():
    trans = (
        Transaction("t1", "a1", "c1", -100, "2025-10-01", ""),
        Transaction("t2", "a1", "c1", -200, "2025-10-02", ""),
        Transaction("t3", "a1", "c2", -300, "2025-10-02", ""),
    )
    avg = forecast_expenses("c1", trans, 2)
    assert avg == -150

def test_forecast_expenses_empty():
    trans = ()
    avg = forecast_expenses("c1", trans, 3)
    assert avg == 0

def test_measure_time():
    def slow_func(x):
        time.sleep(0.1)
        return x
    result, elapsed = measure_time(slow_func, 5)
    assert result == 5
    assert elapsed > 50  # должно занять >50 ms

def test_cache_speed():
    trans = (Transaction("t1", "a1", "c1", -100, "2025-10-01", ""),)
    forecast_expenses.cache_clear()
    _, t1 = measure_time(forecast_expenses, "c1", trans, 1)
    _, t2 = measure_time(forecast_expenses, "c1", trans, 1)
    assert t2 < t1  # кэш быстрее
