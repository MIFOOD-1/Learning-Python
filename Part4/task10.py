from timeit import timeit
from math import sqrt

s = "from math import sqrt; x = 100"
n = 1000000

print('math.sqrt :', timeit('sqrt(x)', setup=s, number=n))
print('x ** 0.5  :', timeit('x ** 0.5', setup=s, number=n))
print('pow       :', timeit('pow(x, 0.5)', setup=s, number=n))