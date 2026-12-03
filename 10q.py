"""Квест 1: генератор транзакцій + декоратори @shadow і @suspicious_counter."""


def parse_amount(line):
    """Повертає суму з рядка 'payment 120' або None, якщо рядок некоректний."""
    parts = str(line).split()
    if len(parts) != 2:          # не той формат
        return None
    try:
        return float(parts[1])   # сума не число -> ValueError
    except ValueError:
        return None


def shadow(limit=200):
    """Декоратор-фабрика: друкує кожен елемент і попереджає при перевищенні ліміту."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            gen = func(*args, **kwargs)
            total = 0
            warned = False
            while True:
                try:
                    line = next(gen)
                except StopIteration as e:
                    return e.value           # фінальна сума від генератора
                print(line)                  # кожен елемент іде в консоль
                amount = parse_amount(line)
                if amount is not None:       # некоректні рядки ігноруємо
                    total += amount
                    if total > limit and not warned:
                        print("Тіньовий ліміт перевищено. Активую схему")
                        warned = True
                yield line                   # передаємо елемент далі
        return wrapper
    return decorator


def suspicious_counter(threshold=200):
    """Незалежний декоратор: рахує суму, що не влізла в threshold, і попереджає."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            gen = func(*args, **kwargs)
            total = 0
            warned = False
            while True:
                try:
                    line = next(gen)
                except StopIteration as e:
                    overflow = max(0, total - threshold)
                    print(f"[suspicious] Сума, що не влізла в ліміт: {overflow:g}")
                    return e.value
                amount = parse_amount(line)
                if amount is not None:
                    total += amount
                    if total > threshold and not warned:
                        print(f"[suspicious] Поріг {threshold} перевищено!")
                        warned = True
                yield line
        return wrapper
    return decorator


@suspicious_counter(threshold=300)
@shadow(limit=200)
def transactions(lines):
    """Генератор: по черзі віддає рядки, в кінці повертає суму коректних."""
    total = 0
    for line in lines:
        yield line
        amount = parse_amount(line)
        if amount is not None:
            total += amount
    return total


if __name__ == "__main__":
    data = ["payment 120", "refund 50", "transfer 300", "hello", "payment abc", "refund 80"]

    gen = transactions(data)
    while True:
        try:
            next(gen)
        except StopIteration as e:
            print("Фінальна сума:", f"{e.value:g}")
            break