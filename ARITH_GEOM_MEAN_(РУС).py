RED = '\033[31m'
GREEN = '\033[32m'
RESET = '\033[0m'

import math

while True:

    try:

        numbers = [int(x) for x in input(f'{GREEN}Введите ряд чисел, разделенных пробелами, чтобы вычислить среднее арифметическое и среднее геометрическое: {RESET}').split()]
        
        if not numbers:
            print(f'{RED}ОШИБКА{RESET}')
            continue

    except ValueError:
        print(f'{RED}ОШИБКА{RESET}')
        continue
        
    n = len(numbers)

    arith_mean = sum(numbers) / n

    print("Среднее арифметическое: ",arith_mean)

    if any(x < 0 for x in numbers):
        print(f"{RED}ОШИБКА{RESET}")

    else:
        geom_mean = math.prod(numbers) ** (1 / n)
        print("Среднее геометрическое: ", geom_mean)