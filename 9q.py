from abc import ABC, abstractmethod


class Medicine(ABC):
    """Абстрактний базовий клас для лікарських препаратів."""

    def __init__(self, name: str, quantity: int, price: float):
        if not isinstance(name, str):
            raise TypeError("name має бути рядком (str)")
        if not isinstance(quantity, int):
            raise TypeError("quantity має бути цілим числом (int)")
        if not isinstance(price, (int, float)):
            raise TypeError("price має бути числом (float)")
        self.name = name
        self.quantity = quantity
        self.price = float(price)

    @abstractmethod
    def requires_prescription(self) -> bool:
        """Чи потребує препарат рецепта."""
        pass

    @abstractmethod
    def storage_requirements(self) -> str:
        """Умови зберігання препарата."""
        pass

    def total_price(self) -> float:
        """Загальна вартість за замовчуванням: quantity * price."""
        return self.quantity * self.price

    @abstractmethod
    def info(self) -> str:
        """Інформація про препарат."""
        pass


class Antibiotic(Medicine):
    def requires_prescription(self) -> bool:
        return True

    def storage_requirements(self) -> str:
        return "8-15°C, темне місце"

    def info(self) -> str:
        return (
            f"Антибіотик: {self.name} | Кількість: {self.quantity} | "
            f"Ціна за одиницю: {self.price} грн | Загальна вартість: "
            f"{self.total_price():.2f} грн | Рецепт: так | "
            f"Зберігання: {self.storage_requirements()}"
        )


class Vitamin(Medicine):
    def requires_prescription(self) -> bool:
        return False

    def storage_requirements(self) -> str:
        return "15-25°C, сухо"

    def info(self) -> str:
        return (
            f"Вітамін: {self.name} | Кількість: {self.quantity} | "
            f"Ціна за одиницю: {self.price} грн | Загальна вартість: "
            f"{self.total_price():.2f} грн | Рецепт: ні | "
            f"Зберігання: {self.storage_requirements()}"
        )


class Vaccine(Medicine):
    def total_price(self) -> float:
        # Перевизначення: +10% до вартості (холодовий ланцюг)
        return self.quantity * self.price * 1.10

    def requires_prescription(self) -> bool:
        return True

    def storage_requirements(self) -> str:
        return "2-8°C, холодильник"

    def info(self) -> str:
        return (
            f"Вакцина: {self.name} | Кількість: {self.quantity} | "
            f"Ціна за одиницю: {self.price} грн | Загальна вартість: "
            f"{self.total_price():.2f} грн (з націнкою 10%) | Рецепт: так | "
            f"Зберігання: {self.storage_requirements()}"
        )


def print_all(medicines: list) -> None:
    """Одна функція проходить по списку і викликає info() для кожного
    об'єкта. Жодних перевірок типу — тут працює поліморфізм, а не if."""
    for med in medicines:
        print(med.info())


if __name__ == "__main__":
    medicines = [
        Antibiotic("Амоксицилін", 20, 45.50),
        Vitamin("Вітамін C", 60, 8.75),
        Vaccine("Вакцина проти грипу", 10, 320.00),
    ]
    print_all(medicines)