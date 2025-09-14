from vectorize_client import vectorize_client
from vector_db import VectorDB
import numpy as np

def vectorize_client(profile, context):
    """
    Превращает данные клиента в вектор для поиска похожих клиентов
    """
    # Простейший пример: баланс, топ-3 категории расходов
    top_cats = context.get("top_categories", [])
    cat_vector = [context["category_spend"].get(cat, 0) for cat in top_cats]

    balance = profile.get("avg_monthly_balance_KZT", 0)
    inflows = context.get("inflows", 0)
    outflows = context.get("outflows", 0)
    travel_spend = context.get("travel_spend", 0)
    fx_spend = context.get("fx_spend", 0)

    vector = np.array([balance, inflows, outflows, travel_spend, fx_spend] + cat_vector, dtype=float)
    return vector / (np.linalg.norm(vector) + 1e-6)  # нормализация
