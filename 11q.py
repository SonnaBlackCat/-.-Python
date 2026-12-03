"""Квест 2: Документообіг — інтерфейс Document і фабрика DocumentFactory."""

from abc import ABC, abstractmethod


class Document(ABC):
    """Інтерфейс: кожен документ уміє робити render() -> str."""

    @abstractmethod
    def render(self) -> str:
        ...


class Report(Document):
    def render(self) -> str:
        return "=== ЗВІТ ===\nПідсумки за період: все добре."


class Invoice(Document):
    def render(self) -> str:
        return "--- РАХУНОК ---\nДо сплати: 1000 грн."


class Contract(Document):
    def render(self) -> str:
        return "### ДОГОВІР ###\nСторони погодили умови співпраці."


class NullDocument(Document):
    """Null Object: замість винятку для невідомого типу повертаємо 'порожній' документ."""

    def render(self) -> str:
        return "[Невідомий тип документа]"


class DocumentFactory:
    # Словник замість if/elif: тип -> клас
    _types = {
        "report": Report,
        "invoice": Invoice,
        "contract": Contract,
    }

    @staticmethod
    def create(doc_type: str) -> Document:
        cls = DocumentFactory._types.get(str(doc_type).lower(), NullDocument)
        return cls()


if __name__ == "__main__":
    # Клієнтський код: лише doc_type і виклик фабрики, жодних if/elif
    for doc_type in ["report", "invoice", "contract", "memo"]:
        doc = DocumentFactory.create(doc_type)
        print(doc.render())
        print()