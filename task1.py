from dataclasses import dataclass
import uuid

# 1. Dataclass для зберігання даних про клієнта
@dataclass
class Client:
    name: str
    phone: str
    email: str

# 2. Клас із захищеними атрибутами
class Property:
    def __init__(self, title, price, client, area):
        self.id = str(uuid.uuid4())[:8]

        self.title = title  # через setter
        self.client = client
        self.price = price
        self.area = area
        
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

    @property # геттер для повернення площі
    def area(self) -> float:
        return self._area

    @area.setter #сеттер для перевірки площі
    def area(self, value: float):
        if value <= 0:
            raise ValueError("Площа нерухомості має бути більше за нуль!")
        self._area = value

# 3. Блок демонстрації (Main)
if __name__ == "__main__":
    print("- Система агентства нерухомості -")

    try:
        # Отримання даних від користувача
        name_input = input("Введіть назву об'єкта: ")
        price_input = float(input("Введіть ціну: "))
        area_input = float(input("Введіть площу (кв.м): "))

        # Створення об'єктів
        sample_client = Client("Олексій", "+380991234567", "alex@email.com")
        
        # Створення екземпляра класу
        estate = Property(
            title=name_input, 
            price=price_input, 
            client=sample_client, 
            area=area_input
        )

        # Вивід результатів
        print(f"\nОб'єкт [{estate.id}] успішно створено!")
        print(f"Нерухомість: {estate.title}")
        print(f"Власник: {estate.client.name}")
        print(f"Ціна: {estate.price} грн")
        print(f"Площа: {estate.area} кв. м")


        #Інспекція стану об'єкта
        print("\n--- Інспекція внутрішнього стану (vars) ---")
        print(vars(estate))


    except ValueError as e:
        print(f"Помилка: {e}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")