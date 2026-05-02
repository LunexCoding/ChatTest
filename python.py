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

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError('Метод должен быть переопределен в подклассах')

class Dog(Animal):
    def speak(self):
        return f'{self.name} говорит: Гав!'

class Cat(Animal):
    def speak(self):
        return f'{self.name} говорит: Мяу!'

if __name__ == '__main__':
    number = 5
    print(f'The factorial of {number} is {factorial(number)}')

    dog = Dog('Барбос')
    cat = Cat('Мурка')
    print(dog.speak())
    print(cat.speak())