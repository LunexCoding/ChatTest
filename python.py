import os
from abc import ABC, abstractmethod
class Order(ABC):
    def __init__(self, items, base_price):
        self.items = items
        self.base_price = base_price

    @abstractmethod
    def calculate_total(self):
        pass

class RegularOrder(Order):
    def calculate_total(self):
        return self.base_price * len(self.items)

class UrgentOrder(Order):
    def calculate_total(self):
        return (self.base_price * len(self.items)) * 1.2

if __name__ == '__main__':
    # Пример использования классов заказа
    regular_order = RegularOrder(['item1', 'item2'], 10)
    urgent_order = UrgentOrder(['item1', 'item2'], 10)

    print(f'Regular Order Total: {regular_order.calculate_total()}')
    print(f'Urgent Order Total: {urgent_order.calculate_total()}')