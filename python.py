import math

class MathOperations:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError('Деление на ноль недопустимо')
        return a / b

    def ceil(self, a):
        return math.ceil(a)

    def floor(self, a):
        return math.floor(a)