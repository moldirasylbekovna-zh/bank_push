def make_push(product, profile, context):
    name = profile.get("name", f"Клиент {profile['client_code']}")
    month = context.get("month", "сегодня")
    
    def format_currency(amount):
        return f"{int(amount):,}".replace(",", " ") + " ₸"
    
    if product == "Карта для путешествий":
        spend = format_currency(context.get("travel_spend", 0))
        cashback = format_currency(context.get("travel_spend", 0) * 0.04)
        return f"{name}, в {month} вы потратили {spend} на поездки и такси. С тревел-картой вернули бы ≈{cashback}. Открыть карту!"
    
    if product == "Премиальная карта":
        balance = format_currency(profile.get("avg_monthly_balance_KZT", 0))
        return f"{name}, ваш остаток {balance} позволяет получить повышенный кешбэк и бесплатные снятия. Подключите премиальную карту!"
    
    if product == "Кредитная карта":
        cats = ", ".join(context.get("top_categories", []))
        return f"{name}, ваши топ-категории — {cats}. Кредитная карта даст до 10% в любимых категориях и на онлайн-сервисы. Оформить карту."    
    elif product == "Депозит":
        return (f"{name}, у вас на счету {context['balance']:.0f} ₸. Разместите их на депозите и получайте доход каждый месяц. Открыть вклад.")

    elif product == "Инвестиции":
        return (f"{name}, попробуйте инвестиции с низким порогом входа и без комиссий. Начать инвестировать.")

    elif product == "Кредит наличными":
        return (f"{name}, если нужен запас на крупные траты — можно оформить кредит наличными с гибкими выплатами. Узнать лимит.")

    else:
        return f"{name}, у нас есть для вас специальное предложение!"
