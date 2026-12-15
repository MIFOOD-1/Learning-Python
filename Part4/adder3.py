def adder(good, bad, ugly):
    x = [good, bad, ugly]
    res = x[0]
    for temp in x[1:]:        
        res = res + temp
    return res

print(adder('lol', 'kek', 'kkk'))
print(adder(1.2, 3.2, 123))
print(adder(['lol'], ['kek'], ['aaa']))
