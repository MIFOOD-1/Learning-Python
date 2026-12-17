import timeit, functools, math

def fact_rec(n):
    return 1 if n <= 1 else n * fact_rec(n-1)

def fact_reduce(n):
    return functools.reduce(lambda x, y: x * y, range(1, n + 1), 1)

def fact_loop(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res

def fact_math(n):
    return math.factorial(n)

N = 20
for name, func in [
    ('recursion', 'fact_rec(N)'),
    ('reduce', 'fact_reduce(N)'),
    ('loop', 'fact_loop(N)'),
    ('math', 'fact_math(N)')
                ]:
    setup = f'from __main__ import fact_rec, fact_reduce, fact_loop, fact_math; N = {N}'
    t = timeit.timeit(func, setup=setup, number=1000000)
    print(f'{name:10s}: {t:.4f}s')