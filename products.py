# products.py

def select_best_product(profile, context):
    """
    Логика выбора продукта с учётом сигналов из ТЗ.
    Возвращает: лучший продукт, его score, и топ-4 продуктов.
    """
    scores = {}

    # 1. Карта для путешествий
    travel_score = context.get("travel_spend", 0) * 0.04
    scores["Карта для путешествий"] = travel_score

    # 2. Премиальная карта
    premium_score = 0.02 * context.get("balance", 0)  # базовый кешбэк
    premium_score += 0.04 * context.get("spend_premium_categories", 0)  # рестораны/косметика/ювелирка
    scores["Премиальная карта"] = premium_score

    # 3. Кредитная карта
    online_categories = ["Едим дома", "Смотрим дома", "Играем дома"]
    online_spend = sum([context["category_spend"].get(cat, 0) for cat in online_categories])
    top_categories_spend = sum([context["category_spend"].get(cat, 0) for cat in context.get("top_categories", [])])
    credit_score = 0.10 * (online_spend + top_categories_spend)
    scores["Кредитная карта"] = credit_score

    # 4. Обмен валют / мультивалютный
    fx_score = context.get("fx_spend", 0) * 0.02
    scores["Обмен валют"] = fx_score

    # 5. Кредит наличными
    if context.get("balance", 0) < 50_000 and context.get("outflows", 0) > context.get("inflows", 0):
        loan_score = 1_000  # фиктивный высокий бонус для low balance
    else:
        loan_score = 0
    scores["Кредит наличными"] = loan_score

    # 6. Депозит мультивалютный
    deposit_fx_score = 0.01 * context.get("balance", 0) + 0.005 * context.get("fx_spend", 0)
    scores["Депозит мультивалютный"] = deposit_fx_score

    # 7. Депозит сберегательный
    if context.get("volatility", 0) < 0.1:
        scores["Депозит сберегательный"] = 0.01 * context.get("balance", 0)
    else:
        scores["Депозит сберегательный"] = 0

    # 8. Депозит накопительный
    scores["Депозит накопительный"] = 0.008 * context.get("balance", 0)

    # 9. Инвестиции
    scores["Инвестиции"] = 0.005 * context.get("free_cash", 0)

    # 10. Золото
    scores["Золотые слитки"] = 0.003 * context.get("free_cash", 0)

    # Сортировка по score
    top_products = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:4]
    best_product, best_score = top_products[0]

    return best_product, best_score, [p[0] for p in top_products]
