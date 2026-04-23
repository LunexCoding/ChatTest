from python import MathOperations

def main():
    calc = MathOperations()
    print(f'Сложение 5 и 3: {calc.add(5, 3)}')
    print(f'Вычитание 5 из 10: {calc.subtract(10, 5)}')
    print(f'Умножение 4 на 6: {calc.multiply(4, 6)}')
    print(f'Деление 20 на 4: {calc.divide(20, 4)}')

if __name__ == '__main__':
    main()