import json
from functools import reduce
from core.domain import Account, Category, Transaction, Budget

def load_seed(path: str):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    accounts = tuple(Account(**a) for a in data["accounts"])
    categories = tuple(Category(**c) for c in data["categories"])
    transactions = tuple(Transaction(**t) for t in data["transactions"])
    budgets = tuple(Budget(**b) for b in data["budgets"])

    return accounts, categories, transactions, budgets


def add_transaction(trans: tuple[Transaction, ...], t: Transaction) -> tuple[Transaction, ...]:
    return trans + (t,)


def update_budget(budgets: tuple[Budget, ...], bid: str, new_limit: int) -> tuple[Budget, ...]:
    return tuple(
        Budget(b.id, b.cat_id, new_limit if b.id == bid else b.limit, b.period)
        for b in budgets
    )


def account_balance(trans: tuple[Transaction, ...], acc_id: str) -> int:
    acc_trans = filter(lambda t: t.account_id == acc_id, trans)
    return reduce(lambda s, t: s + t.amount, acc_trans, 0)
