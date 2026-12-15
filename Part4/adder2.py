def adder(*x):
    if(not x):
        return 0
    temp = x[0]             #почему так нельзя x[:1] ответ создатся кортеж
    for i in x[1:]:
        temp = temp + i
    return temp

print(adder('lol', 'kek', 'kkk'))
print(adder(1.2, 3.2, 123))
print(adder(['lol'], ['kek'], ['aaa']))

