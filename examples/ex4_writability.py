# Writability: one task, three styles; lazy generators
def sum_even_squares_loop(nums):
    total = 0
    for n in nums:
        if n % 2 == 0:
            total += n * n
    return total

def sum_even_squares_comp(nums):
    return sum(n * n for n in nums if n % 2 == 0)   # generator expression

def sum_even_squares_func(nums):
    return sum(map(lambda n: n * n, filter(lambda n: n % 2 == 0, nums)))

data = range(1, 11)
print(sum_even_squares_loop(data), sum_even_squares_comp(data), sum_even_squares_func(data))

def naturals():            # infinite, but lazy
    n = 1
    while True:
        yield n
        n += 1
from itertools import islice
print(list(islice((n * n for n in naturals()), 5)))
