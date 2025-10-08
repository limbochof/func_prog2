from core.domain import Budget, Transaction
from core.transforms import add_transaction, update_budget, account_balance

def test_add_transaction():
    t = Transaction("1", "a1", "c1", -100, "2025-10-01", "Тест")
    res = add_transaction((), t)
    assert len(res) == 1 and res[0] == t

def test_update_budget():
    b = Budget("b1", "c1", 2000, "month")
    res = update_budget((b,), "b1", 5000)
    assert res[0].limit == 5000

def test_account_balance():
    trans = (
        Transaction("1", "a1", "c1", -100, "2025-10-01", ""),
        Transaction("2", "a1", "c2", 200, "2025-10-01", "")
    )
    assert account_balance(trans, "a1") == 100
