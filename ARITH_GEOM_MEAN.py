RED = '\033[31m'
GREEN = '\033[32m'
RESET = '\033[0m'
RED = '\033[31m'

import math

while True:

    numbers = [int(x) for x in input('Enter a series of numbers separated by spaces to calculate the arithmetic and geometric means: ').split()]

    if ValueError:
        print(f'{RED}Incorrect input!{RESET}')
        
    n = len(numbers)

    arith_mean = sum(numbers) / n
    geom_mean = math.prod(numbers) ** (1 / n)

    print("Arithmetic mean: ",arith_mean)
    print("Geometric mean: ",geom_mean)