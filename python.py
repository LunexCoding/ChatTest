import os

def factorial(n):
    if n < 0:
        raise ValueError('Factorial is not defined for negative numbers')
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

class Order:
    def __init__(self, items, base_price_per_item):
        self.items = items
        self.base_price_per_item = base_price_per_item

    def calculate_total(self):
        return self.items * self.base_price_per_item

class RegularOrder(Order):
    def calculate_total(self):
        total = super().calculate_total()
        # Дополнительные условия для обычного заказа, если необходимо
        return total

class UrgentOrder(Order):
    def __init__(self, items, base_price_per_item, urgency_fee):
        super().__init__(items, base_price_per_item)
        self.urgency_fee = urgency_fee

    def calculate_total(self):
        total = super().calculate_total()
        # Добавление срочной комиссии к общей стоимости заказа
        return total + (self.items * self.urgency_fee)

if __name__ == '__main__':
    number = 5
    print(f'The factorial of {number} is {factorial(number)}')

    # Пример использования классов заказов
    regular_order = RegularOrder(items=3, base_price_per_item=10)
    urgent_order = UrgentOrder(items=2, base_price_per_item=15, urgency_fee=5)

    print(f'Regular Order Total: {regular_order.calculate_total()}')
    print(f'Urgent Order Total: {urgent_order.calculate_total()}')