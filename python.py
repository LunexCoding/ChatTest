import logging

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
    def __init__(self, items, base_price):
        self.items = items
        self.base_price = base_price

    def calculate_total(self):
        raise NotImplementedError('This method should be overridden by subclasses')


class RegularOrder(Order):
    def calculate_total(self):
        return self.base_price


class UrgentOrder(Order):
    def calculate_total(self):
        return self.base_price * 1.2  # 20% increase for urgent orders


if __name__ == '__main__':
    number = 5
    print(f'The factorial of {number} is {factorial(number)}')

    # Пример использования классов заказов
    regular_order = RegularOrder(['item1', 'item2'], 100)
    urgent_order = UrgentOrder(['item3'], 150)

    print(f'Regular Order Total: {regular_order.calculate_total()}')
    print(f'Urgent Order Total: {urgent_order.calculate_total()}')