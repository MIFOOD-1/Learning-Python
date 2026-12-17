
from math import sqrt

res = []
for x in [2, 4, 9, 16, 25]:
    res += [sqrt(x)]
print(res)

res = list(map(sqrt, [2, 4, 9, 16, 25]))
print(res)

res = [sqrt(x) for x in [2, 4, 9, 16, 25]]
print(res)

res = list(sqrt(x) for x in [2, 4, 9, 16, 25])
print(res)