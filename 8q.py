def category_by_amount(amount):
    """Категорія клієнта за сумою угоди"""
    if amount < 100:
        return "Дрібнота"
    elif amount < 1000:
        return "Середнячок"
    else:
        return "Великий клієнт"


def decision_by_status(status):
    """Рішення щодо клієнта за статусом перевірки (match case)"""
    match status:
        case "clean":
            return "Працювати без питань"
        case "suspicious":
            return "Перевірити документи"
        case "fraud":
            return "У чорний список"
        case _:
            return "Невідомий статус"


def process_deals(deals):
    """Головна функція: обробляє список угод і повертає список клієнтів"""
    clients = []

    for deal in deals:
        name = deal["name"]
        amount = deal["amount"]
        status = deal["status"]

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print(f"{name}: Фальшиві дані")
            continue  

        category = category_by_amount(amount)
        decision = decision_by_status(status)

        clients.append((name, category, decision))

    return clients


if __name__ == "__main__":
    deals = [
        {"name": "ТОВ «Сонце»", "amount": 45, "status": "clean"},
        {"name": "ФОП Коваль", "amount": 500, "status": "suspicious"},
        {"name": "Група «Вертикаль»", "amount": 5000, "status": "clean"},
        {"name": "ФОП Мельник", "amount": 1500, "status": "fraud"},
        {"name": "ТОВ «Риск»", "amount": 99.99, "status": "unknown"},
        {"name": "Фейкова фірма", "amount": "багато", "status": "clean"},
    ]

    clients = process_deals(deals)

    print("\n=== СПИСОК КЛІЄНТІВ ===")
    for name, category, decision in clients:
        print(f"Ім'я: {name} | Категорія: {category} | Рішення: {decision}")
        
        