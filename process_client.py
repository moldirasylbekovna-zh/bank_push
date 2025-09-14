# process_client.py
import pandas as pd
import random
import plotly.graph_objs as go
import plotly.io as pio
from products import select_best_product
from generate_push import make_push

def process_one_client(client_id, tx_file, tr_file):
    # Чтение данных
    tx = pd.read_csv(tx_file)
    tr = pd.read_csv(tr_file)

    # --- Аналитика транзакций ---
    category_spend = (
        tx.groupby("category")["amount"].sum().to_dict()
        if "category" in tx.columns else {}
    )

    travel_spend = sum([
        category_spend.get(cat, 0)
        for cat in ["Путешествия", "Такси", "билеты", "поезда", "самолёты"]
    ])

    fx_spend = (
        tx[tx["currency"] != "KZT"]["amount"].sum()
        if "currency" in tx.columns else 0
    )

    balance = (
        tr["balance"].iloc[-1]
        if "balance" in tr.columns else tx["amount"].mean()
    )
    balance = round(balance * random.uniform(0.9, 1.1), 2)

    # --- Профиль клиента ---
    profile = {
        "client_code": client_id,
        "name": f"Клиент {client_id}",
        "status": random.choice(
            ["Стандартный клиент", "Премиум клиент", "VIP клиент"]
        ),
        "age": random.randint(25, 45),
        "city": random.choice(["Алматы", "Астана", "Шымкент", "Караганда"]),
        "avg_monthly_balance_KZT": balance,
    }

    # --- Контекст ---
    top_categories = (
        tx["category"].value_counts().head(3).index.tolist()
        if "category" in tx.columns else []
    )
    random.shuffle(top_categories)

    context = {
        "travel_spend": travel_spend,
        "fx_spend": fx_spend,
        "category_spend": category_spend,
        "top_categories": top_categories,
        "balance": balance,
        "inflows": random.randint(50_000, 500_000),
        "outflows": random.randint(50_000, 500_000),
        "month": random.choice([
            "январь","февраль","март","апрель","май","июнь",
            "июль","август","сентябрь","октябрь","ноябрь","декабрь"
        ]),
        "free_cash": balance - travel_spend - fx_spend,
        "regular_topups": random.randint(10_000, 200_000),
        "volatility": (
            tx["amount"].std() / tx["amount"].mean()
            if "amount" in tx.columns else 0.1
        ),
        "spend_premium_categories": sum([
            category_spend.get(cat, 0)
            for cat in ["Ювелирные украшения", "Косметика и Парфюмерия", "Рестораны"]
        ]),
    }

    # --- Рекомендации ---
    best_product, score, top_products = select_best_product(profile, context)

    push_text = make_push(best_product, profile, context)
    push_text = push_text.replace(
        "Оформить карту",
        random.choice(["Оформить карту", "Подключить карту", "Настроить карту"])
    )

    # --- Диаграмма (donut chart) ---
    if category_spend:
        fig = go.Figure(data=[go.Pie(
            labels=list(category_spend.keys()),
            values=list(category_spend.values()),
            hole=0.4  # дырка в центре
        )])
        fig.update_traces(textinfo="label+percent", insidetextorientation="radial")
        fig.update_layout(title="Структура расходов по категориям", legend_title="Категории")

        chart_html = pio.to_html(fig, full_html=False)
    else:
        chart_html = "<p>Нет данных по расходам</p>"

    return {
    "client_code": client_id,
    "product": best_product,
    "score": score,
    "push_notification": push_text,
    "top_products": top_products,
    "profile": profile,
    "context": context,
    "category_chart": chart_html,  # <-- теперь совпадает с HTML-шаблоном
}

