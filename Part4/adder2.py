def adder(x, *y):
    for i in y:
        x = x + i
    return x

print(adder('lol', 'kek', 'kkk'))
print(adder(1.2, 3.2, 123))
print(adder(['lol'], ['kek'], ['aaa']))

