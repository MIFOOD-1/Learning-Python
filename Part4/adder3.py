def adder(**kargs):
    res = list(kargs.values())[0]
    for temp in list(kargs.values())[1:]:        
        res += temp
    return res

print(adder(good='lol', bad='kek', ugly='kkk'))
print(adder(good=1.2, bad=3.2, ugly=123))
print(adder(good=['lol'], bad=['kek'], ugly=['aaa']))
