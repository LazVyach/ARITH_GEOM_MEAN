RED = '\033[31m'
GREEN = '\033[32m'
RESET = '\033[0m'
RED = '\033[31m'

import math

while True:

    numbers = [int(x) for x in input('Введите ряд чисел, разделенных пробелами, чтобы вычислить среднее арифметическое и среднее геометрическое: ').split()]
        
    n = len(numbers)

    arith_mean = sum(numbers) / n
    geom_mean = math.prod(numbers) ** (1 / n)

    print("Среднее арифметическое: ",arith_mean)
    print("Среднее геометрическое: ",geom_mean)