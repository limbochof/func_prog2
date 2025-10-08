import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import streamlit as st

from core.transforms import load_seed, account_balance
from core.filters import by_category, by_date_range, by_amount_range, sum_expenses_recursive
from core.memo import forecast_expenses, measure_time  # для Лабы 3

accounts, categories, transactions, budgets = load_seed("data/seed.json")

st.sidebar.title("Меню")
menu = st.sidebar.radio("Выберите раздел:", ["Overview", "Functional Core", "Reports"])

# -------------------- ЛАБА 1 --------------------
if menu == "Overview":
    st.title("💰 Финансовый менеджер — Лаба 1")
    st.write(f"Счета: {len(accounts)}")
    st.write(f"Категории: {len(categories)}")
    st.write(f"Транзакции: {len(transactions)}")
    total_balance = sum(account_balance(transactions, acc.id) for acc in accounts)
    st.metric("Суммарный баланс", f"{total_balance} ₸")

# -------------------- ЛАБА 2 --------------------
elif menu == "Functional Core":
    st.title("🧠 Фильтры и рекурсия")

    cat_id = st.selectbox("Категория", [c.id + " — " + c.name for c in categories])
    start = st.date_input("Дата начала", value=None)
    end = st.date_input("Дата конца", value=None)
    min_amt = st.number_input("Минимальная сумма", value=-100000)
    max_amt = st.number_input("Максимальная сумма", value=100000)

    cat_filter = by_category(cat_id.split(" — ")[0])
    date_filter = by_date_range(start.isoformat() if start else "1900-01-01", end.isoformat() if end else "2100-01-01")
    amt_filter = by_amount_range(min_amt, max_amt)

    filtered = tuple(filter(lambda t: cat_filter(t) and date_filter(t) and amt_filter(t), transactions))
    st.write(f"Найдено транзакций: {len(filtered)}")
    st.dataframe([t.__dict__ for t in filtered])

    if st.button("Посчитать расходы по подкатегориям"):
        total = sum_expenses_recursive(categories, transactions, cat_id.split(" — ")[0])
        st.success(f"Общие расходы (с подкатегориями): {total} ₸")

# -------------------- ЛАБА 3 --------------------
elif menu == "Reports":
    st.title("📊 Прогноз расходов (мемоизация)")

    cat_id = st.selectbox("Категория", [c.id + " — " + c.name for c in categories])
    cat_id = cat_id.split(" — ")[0]
    period = st.slider("Периодов для усреднения", 1, 10, 5)

    if st.button("🔮 Рассчитать прогноз"):
        forecast_expenses.cache_clear()
        result_uncached, t1 = measure_time(forecast_expenses, cat_id, tuple(transactions), period)
        result_cached, t2 = measure_time(forecast_expenses, cat_id, tuple(transactions), period)

        st.write(f"⏱️ Без кэша: {t1:.2f} ms")
        st.write(f"⚡ С кэшем: {t2:.2f} ms")
        st.success(f"📈 Прогноз расходов для категории '{cat_id}': {result_cached} ₸")
