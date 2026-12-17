RED = '\033[31m'
GREEN = '\033[32m'
RESET = '\033[0m'

import math

while True:

    try:

        numbers = [int(x) for x in input(f'{GREEN}Enter a series of numbers separated by spaces to calculate the arithmetic and geometric means: {RESET}').split()]
        
        if not numbers:
            print(f'{RED}ERROR{RESET}')
            continue

    except ValueError:
        print(f'{RED}ERROR{RESET}')
        continue
        
    n = len(numbers)

    arith_mean = sum(numbers) / n

    print("Arithmetic mean: ",arith_mean)

    if any(x < 0 for x in numbers):
        print(f"{RED}ERROR{RESET}")

    else:
        geom_mean = math.prod(numbers) ** (1 / n)
        print("Geometric mean: ", geom_mean)