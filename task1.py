from dataclasses import dataclass
from enum import Enum
import uuid

# 1. Enum для типу оголошення
class ListingType(Enum):
    RENT = "Оренда"
    SALE = "Продаж"

# 2. Dataclass для зберігання даних про клієнта
@dataclass
class Client:
    name: str
    phone: str
    email: str

# 3. Новий Dataclass для технічних характеристик нерухомості
@dataclass
class PropertyDetails:
    area: float  # квадратні метри
    rooms: int   # кількість кімнат

    def __post_init__(self):
        # Перевірка площі
        if self.area <= 0:
            raise ValueError("Площа повинна бути більшою за нуль!")
        # Перевірка кількості кімнат
        if self.rooms <= 0:
            raise ValueError("Кількість кімнат має бути хоча б 1!")

# 4. Класичний клас із захищеними атрибутами
class Property:
    def __init__(self, title, price, client, details, listing_type):
        self.id = str(uuid.uuid4())[:8]

        self.title = title  # через setter
        self.client = client
        self.details = details
        self.listing_type = listing_type
        self.price = price
        
    @property #геттер для повернення вартості
    def price(self) -> float:
        return self._price
    
    @price.setter #сеттер для перевірки вартості
    def price(self, value: float):
        if value < 0:
            raise ValueError("Ціна нерухомості не може бути від'ємною!")
        self._price = value
    
    @property # геттер для повернення назви
    def title(self):
        return self._title

    @title.setter #сеттер для перевірки довжини назви
    def title(self, value):
        if not isinstance(value, str) or len(value) < 3:
            raise ValueError("Назва має бути рядком і містити мінімум 3 символи!")
        self._title = value

#клас для композиції та керування списком об'єктів
# Виконує роль "Агентства", яке володіє списком нерухомості
class Agency: 
    def __init__(self):
        self._properties = [] # Список для зберігання об'єктів нерухомості

    def add_property(self, prop):
        self._properties.append(prop) #Додає об'єкт Property до бази агентства

    #Фільтрація об'єктів за ціновим діапазоном та типом(RENT/SALE).
    # Повертає список об'єктів, що відповідають умовам.
    def filter_properties(self, min_price, max_price, listing_type):
        filtered = []
        for prop in self._properties:
            if min_price <= prop.price <= max_price and prop.listing_type == listing_type:
                filtered.append(prop)
        return filtered

# 5. Блок демонстрації (Main)
if __name__ == "__main__":
    print("- Система агентства нерухомості -")

    try:
        # Отримання даних від користувача
        name_input = input("Введіть назву об'єкта: ")
        price_input = float(input("Введіть ціну: "))
        area_input = float(input("Введіть площу (кв.м): "))
        rooms_input = int(input("Введіть кількість кімнат: "))

        # Створення об'єктів
        sample_client = Client("Олексій", "+380991234567", "alex@email.com")
        sample_details = PropertyDetails(area=area_input, rooms=rooms_input)
        
        # Створення екземпляра класу
        estate = Property(
            title=name_input, 
            price=price_input, 
            client=sample_client, 
            details=sample_details, 
            listing_type=ListingType.SALE
        )

        # Вивід результатів
        print(f"\nОб'єкт [{estate.id}] успішно створено!")
        print(f"Нерухомість: {estate.title}")
        print(f"Характеристики: {estate.details.area} кв.м, {estate.details.rooms} кімн.")
        print(f"Власник: {estate.client.name}")
        print(f"Ціна: {estate.price} грн")


        #Інспекція стану об'єкта
        print("\n--- Інспекція внутрішнього стану (vars) ---")
        print(vars(estate))


    except ValueError as e:
        print(f"Помилка: {e}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")