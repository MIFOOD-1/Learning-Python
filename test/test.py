# import sys
# import math
# print(sys.platform)
# print(2 ** 100)
# x = 'Spam!'
# print(x * 8)
# print("HAHAHAH")
# name = math.sqrt(85)
# print(name)
# input()

# -------------------------------------
# S = 'Spam'
# print(len(S))

# print(S[0])

# print(S[1])

# print(S[-1])
# print(S[-2])
# print(S[-3])
# print(S[-4])
# # print(S[-5])      //ошибка 
# print(S[0 : 3])

# print(S[1:])
# print(S[:3])
# print(S[-1:])
# print(S[:])

# print(S + 'xyz')
# print(S)    #не изменно 
# print(S * 5)

# S[0] = 'z'      #ошибка
# print(S)       

# S = 'z' + S[1:]
# print(S)

#------------------------------------------------
# S = 'shrubbery'
# L = list(S)         #развернуть в список: [...]
# print(L)

# L[1] = 'c'          #изменить на месте
# print(L)
# result = ''.join(L)          #объекдигить с пустым разделителем
# print(result)            

# B = bytearray(b'spam')  #гибрид байтов/списка
# B.extend(b'eggs')       #b необходимо в пайтон 3.Х
# print(B)
# print(B.decode())       #преобразовать в обычную строку

#------------------------------------------------------------
# S = 'Spam'
# print(S.find('pa'))        #найти смещение подстроки
# print(S)
# print(S.replace('pa', 'XYZ'))   #Заменить вхождения подстроки в S другой подстрокой
# print(S)
# S = S.replace('pa', 'XYZ')
# print(S)

#------------------------------------------------------------
# line = 'aaa,bbb,cccc,dd'
# print(line)
# print(line.split(','))

# S = 'spam'
# print(S.upper())
# print(S.isalpha())

# line = 'aaa,bbb,ccccc,dd\n'
# print(line)                        
# print(line.rstrip())                #удалить пробельные символы с правой стороны
# print(line.rstrip().split(','))     #скомбинировать

#------------------------------------------------------------
# print('%s, eggs, and %s' % ('spam', 'SPAM'))
# print('{0}, eggs and {1}'.format('spam', 'SPAM'))
# print('{}, eggs and {}'.format('spam', 'SPAM'))

# print('{:,.2f}'.format(296999.2567))
# print('%.2f | %+05d' % (3.14159, -42))

# ----------------------------------------------------------
# S = 'spam'
# print(dir(S))
# print(S + 'NI!')
# print(S.__add__('NI!'))
# print(help(S.replace))
#-----------------------------------------------------------

# S = 'A\nB\tC'       # \n - конец строки, \t - табуляция
# print(len(S))       # Как \n, так и \t является только одним символом
# ord('\n')           # \n - один символ, кодируемый как десятичное значение 10
# S = 'A\0B\0C'       # \0, байт с двоичными нулями, не завершает строку
# print(len(S))
# print(S)

# msg = """
# aaaaaaaaaaaaaaaa
# bbbbbbb'''bbbbbbbbb""bbbbbbbbbbbbb'bbbbb
# cccccccccccccccccc
# dddddddd
# """
# print(msg)

#---------------------------------------------------------
# lol = 'sp\xc4m'
# print(lol)

# lol = b'a\x01c'
# print(lol)

# lol = u'sp\u00c4m'
# print(lol)

# print('spam')
# print('spam'.encode('utf8'))
# print('spam'.encode('utf16'))

# lol = '\u00A3', '\u00A3'.encode('latin1'), b'\xA3'.decode('latin1')
# print(lol)


# lol = u'x'.encode() + b'y'
# lol = u'x' + b'y'.decode()
# # lol = u'x' + b'y' //ошибка
# print(lol)
#--------------------------------------------------

# import re
# math = re.match('Hello[\t]*(.*)world', 'Hello Python world')
# print(math.group(1))

# math = re.match('[/:](.*)[/:](.*)[/:](.*)', '/usr/home/:lumberjack')
# print(math.group())
# print(re.split('[/:]', '/usr/home/lumberjack'))

#---------------------------------------------------

# L = [123, 'spam', 1.23]
# print(len(L))

# # print(L[0])
# # print(L[:-1])
# # print(L + [4, 5, 6])
# # print(L * 2)
# # print(L)
# # L += [4, 5, 6]
# # print(L)

# L.append('NT')
# print(L)
# print(L.pop(2))
# print(L)

# M = ['bb', 'aa', 'cc']
# M.sort()
# print(M)

# M.reverse()
# print(M)

#-------------------------------------------------------
# M = [[1,2,3], [4,5,6], [7,8,9]]
# print(M)
# print(M[1])
# print(M[1][2])

# col2 = [row[1] for row in M]
# print(col2)
# print(M[1])
# print(M)
# col2 = [row[1] + 2 for row in M]
# print(col2)
# col2 = [row[1]  for row in M if row[1] % 2 == 0]
# print(col2)

# diag = [M[i][i] for i in [0,1,2]]
# print(diag)

# doubles = [c * 2 for c in 'spam']
# print(doubles)

# print(list(range(4)))
# print(list(range(-6, 7, 2)))
# print([[x ** 2, x ** 3] for x in range(4)])
# print([[x, x / 2, x * 2] for x in range(-6, 7, 2) if x > 0])

# G = (sum(row) for row in M)
# print(next(G))
# print(next(G))
# print(next(G))

# print(list(map(sum, M)))

# print({sum(row) for row in M})
# print({i : sum(M[i]) for i in range(3)})

# print([ord(x) for x in 'spaam'])
# print({ord(x) for x in 'spaam'})
# print({x : ord(x) for x in 'spaam'})
# print((ord(x) for x in 'spaam'))


# print(type([x for x in 'abc']))
# print(type({x for x in 'abc'}))
# print(type({x: ord(x) for x in 'abc'}))
# print(type((x for x in 'abc')))

#--------------------------------------------------
# D = {'food': 'Spam', 'quantity': 4, 'color': 'pink'}
# print(D['food'])
# D['quantity'] += 1
# print(D)

# D = {}
# D['name'] = 'Bob'
# D['job'] = 'dev'
# D['age'] = 40
# print(D)
# print(D['name'])


# bob1 = dict(name = 'Bob', job = 'dev', age = 40, aname1 = 'Bob1', ajob2 = 'dev2', age3 = 403)
# print(bob1)

# bob2 = dict(zip(['name', 'job', 'age'], ['Bob', 'dev', 40]))
# print(bob2)

#так как у меня версия новая, у меня добавляется по порядку добавления элементов

# rec = {'name': {'first': 'Bob', 'last': 'Smith'},
#         'jobs': ['dev', 'mgr'],
#         'age': 40.5}
# print(rec['name'])
# print(rec['name']['last'])
# print(rec['jobs'])
# print(rec['jobs'][-1])
# rec['jobs'].append('janitor')
# print(rec)

#--------------------------------------------------------------------
# D = {'a' : 1, 'c' : 2, 'b' : 3}
# print(D)

# D['e'] = 99
# print(D)

# #D['f'] - ошибка

# print('f' in D)

# if not 'f' in D:
#     print('missing')

# if 'f' in D:
#     print('missing')
#     print('no, really ...') 
# print('hehe')


# value = D.get('x', 0)
# print(value)
# D['x'] = 100
# value = D['x'] if 'x' in D else 0
# print(value)

# Ks = list(D.keys())
# print(Ks)

# Ks.sort()
# print(Ks)

# for key in Ks:
#     print(key, '=>' , D[key])

# for key in sorted(D):
#     print(key, '=>', D[key])

#-------------------------------------------------------
# for c in 'spam':
#     print(c.upper())

# x = 5
# while x > 0:
#     print('spam!' * x)
#     x -= 1

# squares = [x **  2 for x in [1, 2, 3, 4, 5]]
# print(squares)

# squares = []
# for x in [1,2,3,4,5]:
#     squares.append(x ** 2)
# print(squares)

#-----------------------------------------------------

# T = (1, 2, 3, 4)
# print(len(T))
# print(T + (5, 6))
# print(T[0])
# print(T.index(4))
# print(T.count(4))

# #T[0] = 2 //ошибка кортежи нельзя менять
# T = (2,) + T[1:]
# print(T)

# T = 'spam', 3.0, [11, 22, 33]
# print(T[1])
# print(T[2][1])

# #T.append(4) //ошибка нет атрибута и по сути это изменение 

#---------------------------------------------------------------
# f = open('data.txt', 'w')
# f.write('hello\n')
# f.write('world\n')
# f.close()

# f = open('data.txt')
# text = f.read()
# print(text)
# print(text.split())
# f.close()

# for line in open('data.txt'): print(line)

# print(dir(f))

# import struct
# packed = struct.pack('i4sh', 7, b'spam', 8)
# print(packed)

# file = open('data.bin', 'wb')
# print(file.write(packed))
# file.close()

# data = open('data.bin', 'rb').read()
# print(data)
# print(data[4 : 8])
# print(list(data))
# print(struct.unpack('>i4sh', data))

#-------------------------------------------------
# S = 'sp\xc4m'
# print(S)
# print(S[2])

# file = open('unidata.txt', 'w', encoding='utf-8')
# print(file.write(S))
# file.close()
# text = open('unidata.txt', encoding='utf-8').read()
# print(text)
# print(len(text))

# raw = open('unidata.txt', 'rb').read()
# print(raw)
# print(len(raw))

# print(text.encode('utf-8'))
# print(text.encode('utf-16'))
# print(len(text.encode('latin-1')), len(text.encode('utf-16')))
# print(b'\xff\xfes\x00p\x00\xc4\x00m\x00'.decode('utf-16'))
# file.close()

# import codecs
# print(codecs.open('unidata.txt', encoding='utf8').read())
# print(open('unidata.txt', 'rb').read())
# print(open('unidata.txt').read())

#--------------------------

# X = set('spam')
# Y = {'h', 'a', 'm'}

# print(X, Y)
# print(X & Y)
# print(X | Y)
# print(X - Y)
# print(X > Y)
# print([n ** 2 for n in [1, 2, 3, 4]])
# print({n ** 2 for n in [1, 2, 3, 4]})

# print(list(set([1,2,1,3,1])))
# print(set('spam') - set('ham'))
# print(set('spam') == set('asmp'))

# print('p' in set('spam'), 'p' in 'spam', 'ham' in['eggs', 'spam', 'ham'])

# print(1/3)
# print((2/3) + (1/2))
# import decimal
# d = decimal.Decimal('3.141')
# print(d+1)
# decimal.getcontext().prec = 2
# print(decimal.Decimal('1.00') / decimal.Decimal('3.00'))
# from fractions import Fraction
# f = Fraction(2, 3)
# print(f + 1)
# print(f + Fraction(1, 2))
# print(1>2, 1<2)
# print(bool('spam'))
# X = None
# print(X)
# L = [None] * 100
# print(L)

#---------------------------------------------------------------
# L = [None] * 100
# print(type(L))
# print(type(type(L)))

# if type(L) == type([]):
#         print('yes')
# else:
#         print('no')
# if type(L) == list:
#     print('yes')

#-------------------------------------------------------------

# class Worker:
#         def __init__(self, name, pay):            #инициализировать при создании
#             self.name = name                    #новый обхект 
#             self.pay = pay
#         def lastName(self):
#                 return self.name.split()[-1]       #разбить строку по проблеам
#         def giveRaise(self, percent):
#                self.pay *= (1.0 + percent)          #обновить pay на месте

# bob = Worker('Bob Smith', 50000)
# sue = Worker('Sue Jones', 60000)

# print(bob.lastName())
# print(sue.lastName())

# print(sue.giveRaise(.10))
# print(sue.pay)
# print(sue.name)

#--------------------------------------------------------------
#Chapter 5
# y = 10
# x = 10.0
# print(y <= x)

a = 3   #имя создается не объявляется заранее
b = 4

# print(a + 1, a - 1)
# print(b * 3, b / 2)
# print(a % 2, b ** 2)
# print(2 + 4.0, 2.0 ** b)
# print(b / 2 + a)
# print(b / (2.0 + a))

# print(1 / 2.0)
# num = 1 / 3.0
# print(num)
# print('%e' % num)
# print('%4.2f' % num)
# print('{0:4.2f}'.format(num))

# repr('spam')
# print('spam')

#---------------------------------------------------------

# print(1 < 2)
# print(2.0 >= 1)
# print(2.0 == 2.0)
# print(2.0 != 2.0)

# X = 2
# Y = 4
# Z = 6

# print(X < Y < Z)
# print(X < Y and Y < Z)
# print(X < Y > Z)
# print(X < Y and Y > Z)
# print(1 < 2 < 3.0 < 4)
# print(1 > 2 > 3.0 > 4)

# print(1 == 2 < 3) #то же что и 1 == 2 and 2 < 3
# print(1.1 + 2.2 == 3.3)
# print(1.1 + 2.2)
# print((int)(1.1 + 2.2) == (int)(3.3))

# X = Y // Z
# print(X)
# X = Y / float(Z)
# print(X)

# from__future__iport division #Делает доступным поведение / из Python З.Х
# import math
# print(math.floor(2.5))
# print(math.floor(-2.5))
# print(math.trunc(2.5))
# print(math.trunc(-2.5))

# print(5 / 2, 5 / -2)
# print(5 // 2, 5 // -2)
# print(5 / 2.0, 5 / -2.0)
# print(5 // 2.0 , 5 // -2.0)


# import math
# print(5 / -2)
# print(5 // -2)
# print(math.trunc(5 / -2))


# print((5 / 2), (5 / 2.0), (5 / -2.0), (5 / -2))
# print((5 // 2), (5 // 2.0), (5 // -2.0), (5 // -2))
# print((9 / 3), (9 / 3.0), (9 // 3), (9 // 3.0))

#-------------------------------------------------------------


# print(0o1, 0o20, 0o377)
# print(0x01, 0x10, 0xFF)
# print(0b1, 0b10000, 0b11111111)

# print(0xFF, (15 * (16 ** 1)) + 15 * (16 ** 0))
# print(0x2F, (2 * (16 ** 1)) + (15 * (16 ** 0)))
# print(0xF, 0b1111, (1 * (2 ** 3) + 1 * (2 ** 2) + 1 * (2 ** 1) + 1 * (2 ** 0)))

# print(oct(64), hex(64), bin(64))

# print(64, 0o100, 0x40, 0b1000000)
# print(int('64'), int('100', 8), int('40', 16), int('1000000', 2))
# print(int('0x40', 16), int('0b1000000', 2))
# print(int('100', 10))

# print('{0:o}, {1:x}, {2:b}'.format(64, 64, 64))
# print('%o, %x, %x, %X,' % (64, 64, 255, 255))
# print(0o1, 0o20, 0o377)

# x = 1
# print(x << 2)
# print(x | 2)
# print(x & 1)

# X = 0b0001
# print(X << 2)
# print(bin(X << 2))
# print(bin(X | 0b010))
# print(bin(X & 0b1))

# X = 0xFF
# print(bin(X))
# print(X ^ 0b10101010)
# print(bin(X ^ 0b10101010))
# print(int('01010101', 2))
# print(hex(85))

# X = 99
# print(bin(X), X.bit_length(), len(bin(X)) - 2)
# print(bin(256), (256).bit_length(), len(bin(256)) - 2)

#-------------------------------------------------------------
# import math
# print(math.pi, math.e)
# print(math.sin(2 * math.pi / 180))
# print(math.sqrt(144), math.sqrt(2))
# print(pow(2, 4), 2 ** 4, 2.0 ** 4.0)
# print(abs(-42.0), sum((1, 2, 3, 4)))
# print(min(3, 1, 2, 4), max(3, 1, 2 ,4))
# print(math.floor(2.567), math.floor(-2.567))
# print(math.trunc(2.567), math.trunc(-2.567))
# print(int(2.257), int(-2.567))
# print(round(2.567), round(2.467), round(2.567, 2))
# print('%.1f' %2.567, '{0:.2f}'.format(2.567))

# print((1 / 3.0), round(1 / 3.0, 3), ('%.2f' % (1 / 3.0)))

# import math
# print(math.sqrt(144))
# print(144 ** .5)
# print(pow(144, .5))
# print(math.sqrt(1234567890))
# print(1234567890 ** 0.5)
# print(pow(1234567890, .5))

# import random
# # print(random.random())
# # print(random.random())

# # print(random.randint(1, 10))
# # print(random.randint(1, 10))

# print(random.choice(['Life of Brian', 'Holy Grail', 'Meaning of life']))
# print(random.choice(['Life of Brian', 'Holy Grail', 'Meaning of life']))

# suits = ['hearts', 'clubs', 'diamonds', 'spades']
# random.shuffle(suits)
# print(suits)
# random.shuffle(suits)
# print(suits)

#------------------------------
# print(0.1 + 0.1 + 0.1 - 0.3)

# from decimal import Decimal
# print(Decimal('0.1') + Decimal('0.1') + Decimal('0.1') - Decimal('0.3'))

# import decimal
# print(decimal.Decimal(1) / decimal.Decimal(7))
# decimal.getcontext().prec = 4
# print(decimal.Decimal(1) / decimal.Decimal(7))
# print(decimal.Decimal(0.1) + decimal.Decimal(0.1) + decimal.Decimal(0.1) - decimal.Decimal(0.3))

# print(1999 + 1.33)
# decimal.getcontext().prec = 2
# pay = decimal.Decimal(str(1999 + 1.33))
# print(pay)

# import decimal
# print(decimal.Decimal('1.00') / decimal.Decimal('3.00'))

# with decimal.localcontext() as ctx:
#     ctx.prec = 2
#     print(decimal.Decimal('1.00') / decimal.Decimal('3.00'))
# print(decimal.Decimal('1.00') / decimal.Decimal('3.00'))

# from fractions import Fraction
# x = Fraction(1, 3)
# y = Fraction(4, 6)

# print(x)
# print(y)

# print(x + y)
# print(x - y)
# print(x * y)

# print(Fraction('.25'))
# print(Fraction('1.25'))
# print(Fraction('.25') + Fraction('1.25'))

# a = 1 / 3.0
# b = 4 / 6.0
# print(a)
# print(b)
# print(a + b)
# print(a - b)
# print(a * b)

# print(0.1 + 0.1 + 0.1 - 0.3)
# from fractions import Fraction
# print(Fraction(1, 10) + Fraction(1, 10) + Fraction(1 , 10) - Fraction(3, 10))

# from decimal import Decimal
# # print(Decimal('0.1') + Decimal('0.1') + Decimal('0.1') - Decimal('0.3'))

# # print(1 / 3)
# # print(Fraction(1, 3))

# # import decimal
# # decimal.getcontext().prec = 2
# # print(Decimal(1) / Decimal(3))

# # print((1 / 3) + (6 / 12))
# # print(Fraction(6, 12))
# # print(Fraction(1, 3) + Fraction(6, 12))

# # decimal.Decimal(str(1/3)) + decimal.Decimal(str(6/12))

# # print(1000.0 / 1234567890)
# # print(Fraction(1000, 1234567890))

# x = Fraction(1, 3)
# print(2.5.as_integer_ratio())
# f = 2.5
# z = Fraction(*f.as_integer_ratio())
# print(z)
# print(x)
# print(x + z)
# print(float(x))
# print(float(z))
# print(float(x+z))
# print(17 / 6)
# print(Fraction.from_float(1.75))
# print(Fraction(*(1.75).as_integer_ratio()))

# print(x)
# print(x + 2)
# print(x + 2.0)
# print(x + (1./3))
# print(x + (4./3))
# print(x + Fraction(4, 3))

# print(4.0 / 3)
# print((4.0 / 3).as_integer_ratio())
# print(x)
# a = x + Fraction(*(4.0 / 3).as_integer_ratio())
# print(a)
# print(22517998136852479 / 13510798882111488.) 
# print(a.limit_denominator(10))

#-----------------------------------------------

# x = set('abcde')
# y = set('bdxyz')

# print(x)
# print(x - y)
# print(x | y)
# print(x & y)
# print(x ^ y)
# print(x > y, x < y)

# print('e' in x)
# print('e' in 'Camelot', 22 in [11,22,33])

# z = x.intersection(y)
# print(z)
# z.update(set(['X', 'Y']))
# print(z)
# z.remove('b')
# print(z)

# for item in set('abc') : print(item * 3)

# S = set([1, 2, 3])
# # print(S | set([3, 4]))
# print(S.union([3, 4]))
# print(S.intersection((1, 3, 5)))
# print(S.issubset(range(-5, 5)))

#-----------------------------------

# set([1, 2, 3, 4])       #вызов во всей версии
# {1, 2, 3, 4}            #вызов в новых версиях с 2.7 и т.д

# print(set([1, 2, 3, 4]))
# print(set('spam'))
# print({1, 2, 3, 4})
# S = {'s', 'p', 'a', 'm'}
# print(S)
# S.add('alot')
# print(S)

# S1 = {1, 2, 3, 4}
# print(S1 & {1, 3})
# print({1, 5, 3, 6} | S1)
# print(S1 - {1, 3, 4})
# print(S1 > {1, 3}) 

# print(S1 - {1, 2, 3, 4})
# print(type({}))
# S = set()
# S.add(1.23)
# print(S)

# print({1, 2, 3}.union([3, 4]))
# print({1, 2, 3}.union({3, 4}))
# print({1, 2, 3}.union(set([3, 4])))
# print({1, 2, 3}.intersection((1, 3, 5)))
# print({1, 2, 3}.issubset(range(-5, 5)))

# print(S)
# #print(S.add([1, 2, 3]))     #ошибка нелья, во множество работают только неизменяемые объекты
# #print(S.add({'a' : 1}))     #ошиька таже, тип нехешируемый
# print(S.add((1, 2, 3)))     # норм так как эт кортеж
# print(S)
# print(S | {(4, 5, 6), (1, 2, 3)})
# print((1, 2, 3) in S)
# print((1, 4, 3) in S)

# print({x ** 2 for x in [1, 2, 3, 4]})
# print({x for x in 'spam'})
# print({c * 4 for c in 'spam'})
# print({c * 4 for c in 'spamham'})
# S = {c * 4 for c in 'spam'}
# print(S)
# print(S | {'mmmm', 'xxxx'})
# print(S & {'mmmm', 'xxxx'})

# L = [1, 2, 1, 3, 2, 4, 5]
# print(set(L))
# L = list(set(L))
# print(L)
# print(list(set(['yy', 'cc', 'aa', 'xx', 'dd', 'aa'])))

# print(set([1, 3, 5, 7]) - set([1, 2, 4, 5, 6]))
# print(set('abcdefg') - set('abdghij'))
# print(set('spam') - set(['h', 'a', 'm']))
# print(set('spam') - set('ham'))

# print(set(dir(bytes)) - set(dir(bytearray)))
# print(set(dir(bytearray)) - set(dir(bytes)))

# L1, L2 = [1, 3, 5, 2, 4], [2, 5, 3, 4, 1]
# print(L1 == L2)

# print(set(L1) == set(L2))
# print(sorted(L1) == sorted(L2))

# print('spam' == 'asmp', set('spam') == set('asmp'), sorted('spam') == sorted('asmp'))

# enginers = {'bob', 'sue', 'ann', 'vic'}
# managers = {'tom', 'sue'}
# print('bob' in enginers)
# print(enginers & managers)
# print(enginers | managers)
# print(enginers - managers)
# print(managers - enginers)
# print(managers > enginers)
# print({'bob', 'sue'} < enginers)
# print(managers | enginers > managers)
# print(managers ^ enginers)
# print((managers | enginers) - (managers ^ enginers))

#-------------------------------------------------------------
# print(type(True))
# print(isinstance(True, int))
# print(True == 1)
# print(True == -1)
# print(True == 2)
# print(True is 1)
# print(True or False)
# print(True + 4)

#---------------------------------------------------------------------------

# L1 = [2, 3, 4]
# L2 = L1
# L1[0] = 24
# print(L1) #[24, 3, 4]
# print(L2) #[24, 3, 4]

# L1 = [2, 3, 4]
# L2 = L1[:]
# L1[0] = 24
# print(L1) #[24, 3, 4]
# print(L2) #[2, 3, 4]


# import сору
# X = copy.copy(Y)          #Создать "поверхностную" копию верхнего уровня
                            # любого объекта Y
# X = сору.deepcopy(Y)      # Создать глубокую копию любого объек

# L = [1, 2, 3]
# M = L                   #М и L ссылаются на один и тот же объект
# print(L == M)           #Одинаковые значения
# print(L is M)           #Одинаковые объекты


# L = [1, 2, 3]
# M = [1, 2, 3]           #М и L ссылаются на один и тот же объект
# print(L == M)           #Одинаковые значения
# print(L is M)           #Разные бъекты        

# X = 42
# Y = 42
# print(X == Y)
# print(X is Y)

# import sys
# print(sys.getrefcount (1))


#-------------------------------------------------------------------------------------------------

# print("shrubbery", 'shrubbery')

# print('knights"s', "knight's")
# print('knights\'s', "knight\"s")

# title = "Meaning " 'of' " Life"     #неявно 
# print(title)

# title = "Meaning", 'of'," Life"     #явно 
# print(title)

# print("Meaning", 'of',"Life")

# s = 'a\nb\tc'
# print(s)
# print(len(s))

# s = 'a\0b\0c'
# print(s)
# print(len(s))

# s = '\001\002\x03'
# print(s)
# print(len(s))

# S = "s\tp\na\x00m"
# print(S)
# print(len(S))

# x = "C:\py\code"
# x
# print(len)


# myfile = open('C:\new\text.dat', 'w') #проблема из форматирования \ используется для символом избежание этого ниже
# myfile = open(r'C:\new\text.dat', 'w') #проблема решена так r, убирает форматирования, из за чего \ так и читается
# myfile = open('C:\\new\\text.dat', 'w') # альтенатива ставить \\, так будет читаться как одна \

# mantra = """Always look
# on the bright
# side of life.
# """
# print(mantra)

# mantra = "lol\n" \
# "lel\n" \
# " hjahahh"
# print(mantra)

# menu = """span      #комментраии здесь добалвяются к строке
# eggs                #тоже самое
# """
# print(menu)

# menu = (
#     "spam\n"           #коммент ыигнорируется 
#     "eggs\n"            #но символы новой строки не являются автоматическими, покажется как есть в интерактивном запуске, а так нет
# )
# print(menu)

# X = 1
# """
# import os
# print(os.getcws())
# """
# Y = 2

# print(len('abc'))
# print('abc' + 'def')
# print('Ni!' * 4)

# myjob = "hacker"
# for c in myjob: print(c, end=' ')

# print("k" in myjob)
# print("z" in myjob)
# print('spam' in 'abcspamdef')

# S = 'spam'
# print(S[0], S[-2])
# print(S[1:3], S[1:], S[:-1] )
# print(S[0: ])

# S = 'abcdefghijklmnop'
# print(S[1:10:2])
# print(S[::2])
# S = 'hello'
# print(S[::-1])
# S = 'abcedfg'
# print(S[5:1:-1])

# print('spam'[1:3])
# print('spam'[slice(1,3)])
# print('spam'[::-1])
# print('spam'[slice(None,None, -1)])

# S = "42"
# I = 1
# print(S + str(I))
# print(int(S) + I)
# print(str(3.1415), float("1.5"))

# print(ord('s'))
# print(chr(115))

# S = '5'
# S = chr(ord(S) + 1)
# print(S)
# S = chr(ord(S) + 1)
# print(S)

# S = 'spam'
# S = S + 'SPAM!'
# print(S)
# S = S[:4] + 'Burger' + S[-1]
# print(S)

# S = 'splot'
# S = S.replace('pl', 'pamal')
# print(S)

# print('That is %d %s bird!' % (1, 'dead'))
# print('That is {0}{1} bird!'.format(1, 'dead'))

# S = 'spam'
# result = S.find('pa')
# print(result)

# S = 'spammy'
# S = S[:3] + 'xx' + S[5:]
# print(S)

# S = 'spammy'
# S = S.replace('mm', 'xx')
# print(S)

# S = 'spammymm'
# S = S.replace('mm', 'xx')
# print(S)

# S = 'xxxxSPAMxxxxSPAMxxxx'
# where = S.find('SPAM')
# print(where)
# S = S[:where] + 'EGGS' + S[(where+4):]
# print(S)

# S = 'spammy'
# L = list(S)
# print(L)

# L[3] = 'x'
# L[4] = 'x'
# print(L)

# S = ''.join(L)
# print(S)

# line = 'aaa bbb ccc'
# col1 = line[0:3]
# col3 = line[8:]
# print(col1)
# print(col3)

# cols = line.split()
# print(cols)

# line = 'bob,hacker,40'
# print(line.split(','))

# line = "i'mSPAMaSPAMlumberjack"
# print(line.split("SPAM"))
# line = ' '.join(line.split("SPAM"))
# print(line)

# line = "The knights who say Ni!\n"
# print(line.rstrip())
# print(line.upper())
# print(line.isalpha())
# print(line.endswith('Ni!\n'))
# print(line.startswith('The'))

# print(line.find('Ni') != -1)
# print('Ni' in line)
# sub = 'Ni!\n'
# print(line.endswith(sub))
# print(line[-len(sub):] == sub)

# exclamation = 'Ni'
# print('The knights who say %s!' % exclamation)
# print('%d %s %g you' % (1, 'spam', 4.0))
# print('%s -- %s -- %s' % (42, 3.14159, [1, 2, 3]))
# print('%(qty)d more %(food)s' % {'qty' : 1, 'food': 'spam'})

# reply = """
# Greetings...
# Hello %(name)s
# Your age is %(age)s
# """

# values = {'name': 'Bob', 'age': 40}
# print(reply % values)

# food = 'spam'
# qty = 10
# print(vars())

# template = '{0}, {1} and {2}'
# print(template.format('spam', 'ham', 'eggs'))

# template = '{motto}, {pork} and {food}'
# print(template.format(motto='spam', pork='ham', food='eggs'))

# template = '{motto}, {0} and {food}'
# print(template.format('ham', motto = 'spam', food = 'eggs'))

# template = '{}, {} and {}'
# print(template.format('spam', 'ham', 'eggs'))

# template = '%s, %s and %s'
# print(template % ('spam', 'ham', 'eggs'))

# template = '%(motto)s, %(pork)s and %(food)s'
# print(template % dict(motto='spam', pork = 'ham', food = 'eggs'))

# X = '{motto}, {0} and {food}'.format(42, motto= 3.14, food= [1, 2])
# print(X)

# print(X.split(' and' ))
# Y = X.replace('and', 'but under no circumstances')
# print(Y)

# import sys
# print('My {1[kind]} runs {0.platform}'.format(sys, {'kind': 'laptop'}))
# print('My {map[kind]} runs {sys.platform}'.format(sys=sys, map={'kind': 'laptop'}))

# somelist = list('SPAM')
# print(somelist)
# print('first={0[0]}, third={0[2]}'.format(somelist))
# print('first={0}, last={1}'.format(somelist[0], somelist[-1]))
# print('first={0}, last={1}'.format(somelist, somelist[-1]))
# parts = somelist[0], somelist[-1], somelist[1:3]
# print(parts)
# print('first={0}, last={1}, middle={2}'.format(*parts))

# print('{0:10} = {1:10}'.format('spam', 123.4567))
# print('{0:>10} = {1:<10}'.format('spam', 123.4567))
# print('{.platform:>10} = {[kind]:<10}'.format(sys,dict(kind='laptop')))

# print('{0:e}, {1:.3e}, {2:g}'.format(3.14159, 3.14159, 3.14159))
# print('{0:f}, {1:.2f}, {2:06.2f}'.format(3.14159, 3.14159, 3.14159))
# print('{0:X}, {1:b}, {2:o}'.format(3,5, 1))
# print('{0:X}, {1:o}, {2:b}'.format(255, 255, 255))

# print(bin(255), int('11111111', 2), 0b11111111)
# print(hex(255), int('FF', 16), 0xFF)
# print(oct(255), int('377', 8), 0o377)

# print('{0:.2f}'.format(1 / 3.0))
# print('%.2f' % (1 /30))

# print('{0:.{1}f}'.format(1 / 3.0, 4))
# print('%.*f' % (4, 1 / 3.0))

# print('{0:.2f}'.format(1.2345))
# print(format(1.2345, '.2f'))
# print('%.2f' % 1.2345)

# print("%s, %s and %s" % (3.14, 42, [1, 2]))
# print('My %(kind)s runs %(platform)s' % {'kind' : 'laptop', 'platform': sys.platform})
# print('My %(kind)s runs %(platform)s' % dict(kind='laptop', platform=sys.platform))
# somelist = list('SPAM')
# parts = somelist[0], somelist[-1], somelist[1:3]
# print('first=%s, last=%s, middle=%s' % parts)

# data = dict(platform= sys.platform, kind='laptop')
# print('My {kind:<8} runs {platform:>8}'.format(**data))
# print('My %(kind)-8s runs %(platform)8s' % data)

# print('{0:b}'.format((2 ** 16) - 1))
# # print('%b' % ((2 ** 16) - 1))       #error
# print(bin((2 ** 16 - 1)))
# print('%s' % bin((2 ** 16) - 1))
# print('{}'.format(bin((2 ** 16) - 1)))
# print('%s' % bin((2 ** 16) - 1)[2:])

# D = dict(name= 'Bob', job= 'dev')
# print('{0[name]} {0[job]} {0[name]}'.format(D))
# print('{name} {job} {name}'.format(**D))
# print('%(name)s %(job)s %(name)s' % D) 

#----------------------------------------------
# print(len([1, 2, 3]))
# print([1, 2, 3] + [4, 5, 6])
# print(['Ni!'] * 4)

# print(str([1, 2]) + '34')
# print([1, 2] + list("34"))
# #print([1, 2] + 34)          #error
# print([1, 2] + ["34"])

# print(3 in [1, 2, 3])
# for x in [1, 2, 3]:
#     print(x, end=' ')

# res = [c * 4 for c in 'SPAM']
# print(res)

# res = []
# for c in 'SPAM':
#         res.append(c * 4)
# print(res)

# print(list(map(abs, [-1, -2, 0, 1, 2])))

# L = ['spam', 'Spam', 'SPAM!']
# print(L[2])
# print(L[-2])
# print(L[1:])

# L = ['spam', 'Spam', 'SPAM!']
# L[1] = 'eggs' 
# print(L)
# L[0:2] = ['eat', 'more']
# print(L)
# L[0:4] = ['spam', 'SPAM']
# print(L)

# L = [1, 2, 3]
# L[1:2] = [4,5]  #замена\вставка
# print(L)

# L[1:1] = [6,7]  #вставка
# print(L)

# L[1:2] = []     #удаление
# print(L)

# L = [1]
# L[:0] = [2, 3, 4]
# print(L)

# L[len(L):] = [5, 6, 7]
# print(L)

# L.extend([8, 9, 10])
# print(L)

# L = ['eat', 'more', 'SPAM']
# L.append('please')
# print(L)
# L.sort()
# print(L)
# L.append(['please', 'lol'])
# print(L)
# print(L[len(L) - 1][1])

# L = ['abc', 'ABD', 'aBe']
# L.sort()
# print(L)

# L = ['abc', 'ABD', 'aBe']
# L.sort(key=str.lower)
# print(L)

# L.sort(key=str.lower, reverse=True)
# print(L)

# L = ['spam', 'eggs', 'ham']
# print(L.index('eggs'))
# L.insert(1, 'toast')
# print(L)
# L.remove('eggs')
# print(L)
# print(L.pop(1))
# print(L)
# print(L.count('spam'))

# L = ['spam', 'eggs', 'ham', 'toast']
# del L[0]
# print(L)
# del L[1:]
# print(L)

#--------------------------------------------------------
# D = {'spam' : 2, 'ham' : 1, 'eggs' : 3}
# # print(D['spam'])
# # print(D)

# # print(len(D))
# # print('ham' in D)
# # print(list(D.keys()))

# D['ham'] = ['grill', 'bake', 'fry']
# print(D)
# del D['eggs']
# print(D)
# D['brunch'] = 'Bacon'
# print(D)
# D = {'spam' : 2, 'ham' : 1, 'eggs' : 3}
# print(list(D.values()))
# print(list(D.items()))
# print(list(D))

# print(D.get('spam'))
# print(D.get('spams'))
# print(D.get('toast', 88))

# print(D)
# D = {'spam' : 2, 'ham' : 1, 'eggs' : 3}
# D2 = {'toast': 4, 'muffin':5, 'eggs':10}
# D.update(D2)
# print(D)

# print(D.pop('muffin'))
# print(D)

# table = {'1975': 'Holy Grail',
#          '1979': 'Life of Brian',
#          '1983': 'The Meaning of Life'}

# year = '1983'
# movie = table[year]
# print(movie)

# for year in table:
#     print(year + '\t' + table[year])


# table = {'Holy Grail': '1975',
#          'Life of Brian': '1979',
#          'The Meaning of Life': '1983'}

# print(list(table.items()))
# print([title for (title, year) in table.items() if year == '1975'])
# Matrix = {}
# Matrix[(2,3,6)] = 10 
# if(2, 3, 6) in Matrix:
#         print(Matrix[(2, 3, 6)])
# else:
#     print(0)

# try:
#     print(Matrix[(2, 3, 6)])
# except KeyError:
#      print(0)

# print(Matrix.get((2, 3, 4), 0))
# print(Matrix.get((2, 3, 6), 0))

# rec = {}
# rec['name'] = 'Bob'
# rec['age'] = 40.5
# rec['job'] = 'developer/manager'
# print(rec['name'])

# print(list(zip(['a', 'b', 'c'] , [1, 2, 3])))
# a = list(zip(['a', 'b', 'c'] , [1, 2, 3]))
# print(a)
# print(a[1])
# D = dict(zip(['a', 'b', 'c'], [1, 2, 3]))
# print(D)

# D = {k: v for (k, v) in zip(['a', 'b', 'c'], [1,2,3])}
# print(D)

# D = {x: x ** 2 for x in [1, 2, 3, 4]}
# print(D)

# D= {c: c* 4 for c in 'SPAM'}
# print(D)

# D = {c.lower(): c + '!' for c in['SPAM', 'EGGS', 'HAM']}
# print(D)

# D = dict.fromkeys(['a', 'b', 'c'], 0)
# print(D)
# D = {k:0 for k in['a', 'b', 'c']}
# print(D)
# D = dict.fromkeys('spam')
# print(D)

# D = {'a' : 1, 'b' : 2, 'c' : 3}
# # print(D)
# K = D.keys()
# V = D.values()
# # print(list(K))
# # print(list(V))
# del D['b']
# # print(D)
# # print(list(K))
# # print(list(V))

# print(K, V)

# print(K | {'x' : 4})
# #print(V & {'x' : 4}.values()) #error

# D = {'a': 1, 'b' : 2, 'c' : 3}
# print(D.keys() & D.keys())
# print(D.keys() & {'b'})
# print(D.keys() & {'b': 1})
# print(D.keys() | {'b', 'c', 'd'})

# D = {'a' : 1}
# print(D)
# print(list(D.items()))
# print(D.items() | D.keys())
# print(D.items() | D)
# print(D.items() | {('c', 3), ('d', 4)})
# print(dict(D.items() | {('c' , 3) , ('d', 4)}))

#-------------------------------------------------------
# print((1, 2) + (3, 4))
# print((1, 2) * 4)
# T = (1, 2, 3, 4)
# print(T[0], T[1:3])

# x = (40) # целое число
# x = (40,) #кортеж

# T = ('cc', 'aa', 'dd', 'bb')
# tmp = list(T)
# tmp.sort()
# print(tmp)
# T = tuple(tmp)
# print(T)
# T = ('cc', 'aa', 'dd', 'bb')
# print(T)
# print(sorted(T))
# T = sorted(T)
# print(T)
# T = (1, 2, 3, 4, 5)
# L = [x + 20 for x in T]
# print(L) 

# T  = (1, 2, 3, 2, 4, 2)
# print(T.index(2))
# print(T.count(2))

# T = (1, [2, 3], 4)
# T[1][0] = 'spam'
# print(T)

# bob = ('Bob', 40.5, ['dev', 'mgr'])
# print(bob)
# print(bob[0], bob[2], bob[2][0])
# from collections import namedtuple
# Rec = namedtuple('Rec1', ['name', 'age', 'jobs'])
# bob = Rec('Bob', age = 40.5, jobs=['dev', 'mgr'])
# print(bob)
# print(bob[0], bob[2])
# print(bob.name, bob.jobs)

# O = bob._asdict()
# print(O['name'], O['jobs'])

# bob = {'name': 'Bob', 'age' : 40.5, 'jobs': ['dev', 'mgr']}
# job, name, age = bob.values()
# print(name, job)

#-----------------------------------
# mygile = open('myfile.txt', 'w')
# print(mygile.write('hello text file\n'))
# print(mygile.write('goodbye text file\n'))
# mygile.close()
# myfile = open('myfile.txt')
# print(myfile.readline())
# print(myfile.readline())
# print(myfile.readline())

# print(open('myfile.txt').read())

# for line in open('myfile.txt'):
#     print(line, end='')

# X, Y, Z = 43, 44, 45
# S = 'Spam'
# D = {'a':1, 'b':2}
# L = [1, 2, 3]
# F = open('datafile.txt', 'w')
# F.write(S + '\n')
# F.write('%s, %s, %s\n' % (X, Y, Z))
# F.write(str(L) + '$' + str(D) + '\n')
# F.close()

# chars = open('datafile.txt').read()
# print(chars)

# F = open('datafile.txt')
# line = F.readline()
# print(line.rstrip())

# line = F.readline()
# parts = line.split(',')
# print(parts)

# numbers = [int(P) for P in parts]
# print(numbers)

# for x in parts:
#     print(int(x) + 2)

# line = F.readline()
# print(line)
# parts = line.split('$')
# print(parts)
# print(eval(parts[0]))
# objects = [eval(P) for P in parts]
# print(objects)


# D = {'a': 1, 'b': 2}
# F = open('datafile.pkl', 'wb')
# import pickle
# pickle.dump(D, F)
# F.close()

# F = open('datafile.pkl', 'rb')
# E = pickle.load(F)
# print(E)

# name = dict(first='Bob', last = 'Smith')
# rec = dict(name = name, job=['dev', 'mgr'], age=40.5)
# print(rec)
# import json
# print(json.dumps(rec))
# json.dump(rec, fp=open('testjson.txt', 'w'), indent=4)
# print(open('testjson.txt').read())
# P = json.load(open('testjson.txt'))
# print(P)

# F = open('data.bin', 'wb')
# import struct
# data = struct.pack('>i4sh', 7, b'spam', 8)
# print(data)
# F.write(data)
# F.close()

# F = open('data.bin', 'rb')
# data = F.read()
# print(data)
# values = struct.unpack('<i4sh', data)
# print(values)

# L = [4, 5, 6]
# X = L * 4
# Y = [L] * 4
# print(X)
# print(Y)
# L[1] = 0
# print(X)
# print(Y)

#-----------------------------------------
# while True:
#     reply = input('Enter text:')
#     if reply == 'stop' : break
#     print(reply.upper())

# while True:
#     reply = input('Enter text:')
#     if reply == 'stop' : break
#     print(int(reply) ** 2)
# print('Bye')

# S = '123'
# T = 'txt'
# print(S.isdigit(), T.isdigit())

# while True:
#     reply = input('Enter text: ')
#     if reply == 'stop':
#         break
#     elif not reply.isdigit():
#         print('Bad' * 8)
#     else:
#         print(int(reply) ** 2)
# print('Bye')

# while True:
#     reply = input('Enter text: ')
#     if reply == 'stop': break
#     try:
#         num = int(reply)
#     except:
#         print('Bad!' * 8)
#     else:
#         print(num ** 2)
# print('Bye')

# while True:
#     reply = input("Enter text: ")
#     if reply == 'stop':
#         break
#     elif not reply.isdigit():
#         print('Bad!' * 8)
#     else:
#         num = int(reply)
#         if num < 20:
#             print('low')
#         else:
#             print(num ** 2)
# print('Bye')

#--------------------------------
# nudge = 1
# wink = 2
# A, B = nudge, wink
# print(A, B)
# [C, D] = [nudge, wink]
# print(C, D)

# nudge = 1
# wink = 2
# nudge, wink = wink, nudge
# print(nudge, wink)

# L = [1, 2, 3, 4]
# while L:
#         front, L = L[0], L[1:]
#         print(front, L)

# seq = [1, 2, 3, 4]
# a, b, c, d = seq
# print(a, b, c, d)
# #a, b = seq              #error
# a, *b = seq
# print(a)
# print(b)

# *a, b = seq
# print(a)
# print(b)

# a, *b, c = seq
# print(a)
# print(b)
# print(c)

# a, *b, c, d = seq
# print(a)
# print(b)
# print(c)
# print(d)

# a, *b, = 'spam'
# print(a, b)

# a, *b, c = 'spam'
# print(a, b, c)

# S = 'spam'
# print(S[0], S[1:])
# print(S[0], S[1:3], S[3])

# L = [1, 2, 3, 4]
# while L:
#     front, *L = L
#     print(front, L)

# seq = [1, 2, 3, 4]
# a, *b = seq
# print(a,b)

# a, b = seq[0], seq[1:]
# print(a,b)

# *a, b = seq
# print(a, b)

# a,b  = seq[:-1], seq[-1]
# print(a,b)

# for(a, *b, c) in [(1, 2, 3, 4), (5, 6, 7, 8)]:
#     print(a, b, c)

#---------------------------------------------------
# a = b = c = 'spam'
# print(a,b,c)

# a = b = []
# b.append(42)
# print(a, b)

# L = [1, 2]
# L = L + [3]
# print(L)
# L.append(4)
# print(L)
# L = L + [5, 6]
# print(L)
# L.extend([7, 8])
# print(L)
# L += [9,10]
# print(L)

# L = [1, 2]
# M = L
# L = L + [3,4]
# print(L)
# print(M)

# L = [1,2]
# M = L
# L += [3,4]
# print(L)
# print(M)

#-------------------------------------------------------------------------------------------
# print([object, ...][, sep=' '][, end='\n'][,file=sys.stdout][, flush=False])

# print()

# x = 'spam'
# y = 99
# z = ['eggs']
# print(x, y, z)

# print()
# print(x, y, z, sep='')
# print(x, y, z, sep=', ')

# print()
# print(x, y, z, end='')
# print(x, y, z, end=''); print(x, y, z)
# print(x, y, z, end='hahaha\n')

# print(x, y, z, end='', sep='   \n     ')

# print(x, y, z, sep='   ', file=open('data.txt', 'w'))
# print(x, y, z)
# print(open('data.txt').read())


# text = '%s: %-.4f, %05d' % ('Result', 3.14159, 42)
# print(text)
# print('%s: %-.4f, %05d' % ('Result', 3.14159, 42))


# import sys
# sys.stdout.write('hello world\n')

# import sys
# temp = sys.stdout
# sys.stdout = open('log.txt', 'a')
# print('spam')
# print(1, 2, 3, end= '')
# sys.stdout.close()
# sys.stdout = temp

# print('bback here')
# print(open('log.txt').read())

# import sys
# sys.stderr.write(('Bad!' * 8) + '\n')

#=-------------------------------------------------------------

# x = 'killer rabbit'
# if x == 'roger':
#     print('shave and a haircut')
# elif x == 'bugs':
#     print('what`s up doc?')
# else:
#     print('Run away! Run away!')

# choice = 'ham'
# print({'spam' : 1.25, 'ham' : 1.99, 'eggs': 0.99, 'bacon' : 1.10}[choice])

# branch = {'spam': 1.25, 'ham' : 1.99, 'eggs' : 0.99}
# print(branch.get('spam', 'Bad choice'))
# print(branch.get('bacon', 'Bad choice'))

# choice = 'bacon'
# choice = 'spam'
# if choice in branch:
#     print(branch[choice])
# else:
#     print('Bad choice')

# try:
#     print(branch[choice])
# except KeyError:
#     print('Bad choice')

# A = 't' if 'spam' else 'f'
# print(A)

# A = 't' if '' else 'f'
# print(A)

# print(['f', 't'][bool('')])
# print(['f', 't'][bool(' ')])

# L = [1, 0, 2, 0, 'spam', '', 'ham', []]
# print(list(filter(bool, L)))

# print([x for x in L if x])
# print(any(L), all(L))

#------------------------------------------------------------------------------

# x = 'spam'
# while x:
#     print(x, end=' ')
#     x = x[1:]

# x = 'spam'
# while x:
#     p = x[0]
#     x = x[1:]
#     print(p, end='')
    
# a = 0; b = 10
# while a < b:
#     print(a, end=' ')
#     a += 1

# x = 10
# while x:
#     x = x - 1
#     if x % 2 != 0: continue
#     print(x, end=' ')


# while True:
#     name = input('Enter name: ')
#     if name == 'stop': break
#     age = input('Enter age: ')
#     print('Hello', name, '=>', float(age) ** 2)

# for x in ['spam', 'eggs', 'ham']:
#     print(x, end=' ')

# sum = 0
# for x in [1, 2, 3, 4]:
#     sum = sum + x
# print(sum)

# prod = 1
# for item in [1, 2 ,3 ,4]: prod *= item; print(prod)

# S = 'lumberjack'
# T = ('and', 'I"M', 'okay')
# for x in S :(print(x, end=' '))
# for x in T: print(x, end =' ')

# T = [(1, 2), (3, 4), (5, 6)]
# for(a, b) in T:
#     print(a, b)

# T = [(1, 2), (3, 4), (5, 6)]
# for x in T:
#     print(x)

# D = {'a' : 1, 'b': 2, 'c': 3}
# # for key in D:
# #     print(key, '=>', D[key])

# D = {'a' : 1, 'b': 2, 'c': 3}
# for (key, key2) in D.items():
#     print(key, '=>', key2)

# # list(D.items())
# # print(D)
# # print(D.items())
# # for(key, value) in D.items():
# #     print(key, '=>', value)

# ((a, b), c) = ((1, 2), 3)
# print(a,b,c)
# for ((a, b,), c) in [((1, 2), 3), ((4, 5), 6)]: print(a,b,c)

# for x in ['spam', 'eggs', 'ham']:
#     print(x, end=' ')

# for ((a, b), c) in [([1, 2], 3), ['XY', 6]]: print(a, b, c)
# for ((a, *b), c) in [([1, 2], 3), ['X', 6]]: print(a, b, c)

# a, b, c = (1, 2 ,3)
# print(a, b, c)

# for (a, b, c) in [(1, 2, 3), (4, 5, 6)]: print(a, b, c)
# for (a, b, c) in (1, 2, 3), (4, 5, 6): print(a, b, c)

# for (a, *b, c) in [(1, 2, 3, 4), (5, 6, 7, 8)]: print(a, b, c)
# for a, *b, c in [(1, 2, 3, 4), (5, 6, 7, 8)]: print(a, b, c)

# for all in [(1, 2, 3, 4), (5, 6, 7, 8)]:
#     a, b, c = all[0], all[1:3], all[3]
#     print(a,b,c)

# for a, b, *c in [[1, 2, 3, 5, 6, 7]]:
#    print(a,b,c)

#--------------------------------------------------------------------
# items = ["aaa", 111, (4, 5), 2.01]
# tests = [(4, 5), 3.14]

# for key in tests:
#     for item in items:
#         if item == key:
#             print(key, 'was found')
#             break
#     else:
#         print(key, "not found")

# for key in tests:
#     if key in items:
#         print(key, "was found")
#     else:
#         print(key, 'not found')

# if tests[0] in items:
#     print('found')
# else:
#     print('not found')


# seq1 = 'spam'
# seq2 = 'scam'

# res = []
# for x in seq1:
#     if x in seq2:
#         res.append(x)
# print(res)


# [x for x in seq1 if seq2]

#------------------------------------------------------------
# print(list(range(5)))
# print(list(range(2, 5)))
# print(list(range(0, 10, 2)))
# print(list(range(-5, 5)))
# print(list(range(5, -5, -1)))
# print(list(range(5, -5)))
# print(list(range(5, -5, -2)))

# for i in range(3):
#     print(i, 'Pythons')
# for i in list(range(3)):
#     print(i, 'Pythons')

# X = 'spam'
# for i in range(len(X)): print(X[i], end=' ')

# S = 'abcdefghijk'
# list(range(0, len(S), 2))
# for i in range(0, len(S), 2): print(S[i], end=' ')

# S = 'abcdefghijk'
# for c in S[::2]: print(c, end=' ')
# print('\n',c)

# L = [1, 2, 3, 4, 5]
# for i in range(len(L)):
#     L[i] += 1
# else:
#     print(L)

# L1 = [1,2,3,4]
# L2 = [5,6,7,8]
# print(list(zip(L1, L2)))
# for(x, y) in zip(L1, L2):
#     print(x, y, '--', x+y)
# for x in zip(L1, L2):
#     print(x, '--', x[0] + x[1])

# T1, T2, T3 = (1,2,3), (4,5,6), (7,8,9)
# print(T3)
# print(list(zip(T1,T2, T3)))

# S1 = 'abc'
# S2 = 'xyz123'
# print(list(zip(S1, S2)))

# print(list(map(ord, 'spam')))

# res = []
# for c in 'spam': res.append(ord(c))
# print(res)

#---------------------------------------------------------------------------

# D1 = {'spam': 1, 'eggs':3, 'toast': 5}
# print(D1)

# D1 = {}
# D1['spam'] = 1
# D1['eggs'] = 3
# D1['toast'] = 5

# keys = D1.keys()
# vals = D1.values()

# keys = ['spam', 'eggs', 'toast']
# vals = [1, 3, 5]

# print(list(zip(keys, vals)))

# D2 = {}
# for(k,v) in zip(keys, vals): 
#     D2[k] = v
#     print(D2)
# print(D2)

# D3 = dict(zip(keys, vals))
# print(D3)
# {k: v for (k, v) in zip(keys, vals)}

#-------------------------------------------------------------------------
# S = 'spam'
# offset = 0
# for item in S:
#     print(item, 'appears at offser', offset)
#     offset += 1

# S = 'spam'
# for (offset, item) in enumerate(S):
#     print(item, 'appears at offset', offset)

# print(tuple(enumerate(S)))

# E = enumerate(S)
# print(next(E))
# print(next(E))
# print(next(E))
# print(next(E))
# print(S)

# [c * i for (i,c) in enumerate(S)]

# for(i, l) in enumerate(open('test.txt')):
#     print('%s) %s' % (i, l.strip()))


# print(open('script2.py').read())

# f = open('script2.py')
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())

# f = open('script2.py')
# print(f.__next__(), end=' ')
# print(f.__next__(), end=' ')
# print(f.__next__(), end=' ')
# print(f.__next__(), end=' ')
# print(f.__next__(), end=' ')

# for line in open('script2.py'):
#     print(line.upper(), end='')

# f = open('script2.py')
# while True:
#     line = f.readline()
#     if not line: break
#     print(line.upper(), end='')

# f = open('script2.py')
# print(f.__next__())
# print(f.__next__())

# f = open('script2.py')
# print(next(f))
# print(next(f))

# L = [1, 2, 3]
# I = iter(L)
# print(I.__next__())
# print(I.__next__())
# print(I.__next__())
# print(I.__next__())

# L = [1, 2, 3]
# for X in L:
#     print(X ** 2, end=' ')

# I = iter(L)
# while True:
#     try:
#         X = next(I)
#     except StopIteration:
#         break
#     print(X ** 2, end=' ')

# D = {'a' : 1, 'b' : 2, 'c' : 3}
# for key in D.keys():
#     print(key, D[key])

# I = iter(D)
# # print(next(I))
# # print(next(I))
# print(next(I))
# print(next(I))


# for key in D:
#     print(key, D[key])

# R = range(5)
# print(R)

# I = iter(R)
# print(next(I))
# print(next(I))

# print(list(range(5)))

#--------------------------------------------
# L = [1, 2, 3, 4, 5]
# for i in range(len(L)):
#     L[i] += 10
# print(L)

# L = [x + 10 for x in L]
# print(L)
# L = {x + 10 for x in L}
# print(L)

# f = open('script2.py')
# lines = f.readlines()
# print(lines)

# lines = [line.rstrip() for line in lines]
# print(lines)

# lines = [line.upper() for line in lines]
# print(lines)

# lines = [line.split() for line in lines]
# print(lines)

#---------------------------------------------------------

# lines = [line.rstrip() for line in open('script2.py') if line[0] == 'p']
# print(lines)

# res = []
# for line in open('script2.py'):
#     if line[0] == 'p':
#         res.append(line.rstrip())
# print(res)

# line = [line.rstrip() for line in open('script2.py') if line.rstrip()[-1].isdigit()]
# print(line)

# print([x + y for x in 'abc' for y in 'lmn'])

#-------------------------------------------------------

# uppers = [line.upper() for line in open('script2.py')]
# print(uppers)

# print(map(str.upper, open('script2.py')))
# print(list(map(str.upper, open('script2.py'))))

# print(sorted(open('script2.py')))
# print(list(zip(open('script2.py'), open('script2.py'))))
# print(list(enumerate(open('script2.py'))))
# print(list(filter(bool, open('script2.py'))))

# import functools, operator
# print(functools.reduce(operator.add, open('script2.py')))

# print(list(open('script2.py')))
# print(tuple(open('script2.py')))
# print('...'.join(open('script2.py')))

# a, b, c, d = open('script2.py')
# print(a, d)

# a, *d = open('script2.py')
# print(a, d)

# print('y = 2\n' in open('script2.py'))
# print('x = 2\n' in open('script2.py'))

# L =[11, 22, 33 ,44]
# L[1:3] = open('script2.py')
# print(L)

# L = [11]
# L.extend(open('script2.py'))

# L = [11]
# L.append(open('script2.py'))
# print(L)
# print(list(L[1]))

# print(set(open('script2.py')))
# print({line for line in open('script2.py')})
# print({ix : line for ix, line in enumerate(open('script2.py'))})

# print({line for line in open('script2.py') if line[0] == 'p'})
# print({ix : line for ix, line in enumerate(open('script2.py')) if line[0] == 'p'})

# def f (a, b, c, d): print(a, b, c, d, sep='&')
# print(f(1, 2, 3, 4))
# print(f(*[1, 2, 3, 4]))

# X = (1, 2)
# Y = (3, 4)

# print(list(zip(X, Y)))
# A, B = zip(*zip(X, Y))
# print(A)
# print(B)

# R = range(10)
# I = iter(R)
# print(next(I))
# print(next(I))
# print(next(I))

# print(R)
# print(list(R))

# M = map(abs, (-1, 0, 1))
# print(M)

# print(next(M))
# print(next(M))
# print(next(M))
# # print(next(M))

# for x in M: print(x)

# M = map(abs, (-1, 0, 1))
# for x in M: print(x)

# print(list(map(abs, (-1, 0, 1))))

# Z = zip((1, 2, 3), (10, 20, 30))
# print(Z)
# print(list(Z))

# for pair in Z: print(pair)

# Z = zip((1, 2, 3), (10, 20, 30))
# for pair in Z: print(pair)


# Z = zip((1, 2, 3), (10, 20, 30))
# print(next(Z))

# print(tuple(filter(bool, ['spam', '', 'ni'])))
# M =  [x for x in ['spam', '', 'ni'] if bool (x)]
# print(M)
# print([x for x in ['spam' , '' , 'ni' ] if x])

# Z = zip((1, 2, 3), (10, 11, 12))
# I1 = iter(Z)
# I2 = iter(Z)
# print(Z)
# print(I1)
# print(I2)

# print(next(Z))
# print(next(I1))
# print(next(I2))

# M = map(abs, (-1, 0, 1))
# I1 = iter(M); I2 = iter(M)
# print(next(I1), next(I1), next(I1))
# # print(next(I2))

# M = map(abs, (-1, 0, 1))
# I1 = iter(M); I2 = iter(M)

# for x in M: print(x)
# for x in I1: print(x)       #я как понимаю потому м и так является итераторм потому ай1 и ай2 просто ссылки на него 


# with open('file.txt', encoding='utf-8') as f:
#     for line in f:
#         print(line, end='')

#--------------------------------------------------------------------

# import sys
# print(dir(sys))
# print(len(dir(sys)))
# print(len([x for x in dir(sys) if not x.startswith('__')]))

# print(dir([]))
# print(dir(''))

# print(len(dir([])),len([x for x in dir([]) if not x.startswith('__')]))
# print(len(dir('')),len([x for x in dir('') if not x.startswith('__')]))

# print([a for a in dir(list) if not a.startswith('__')])
# print([a for a in dir(dict) if not a.startswith('__')])

# def dir1(x) : return [a for a in dir(x) if not a.startswith('__')]
# print(dir1(tuple))
# print(dir(str) == dir(''))
# print(dir(list) == dir([]))
# print(list() == [])

# import sys
# print(sys.__doc__)
# print(sys.getrefcount.__doc__)
# print(int.__doc__)
# print(map.__doc__)

# import sys
# print(help(sys.getrefcount))
# print(help(dict))
# print(help(str.replace))
# print(help(''.replace))
# print(help(ord))
#-------------------------------------------------------------------------------
# def times(x, y):
#     return x * y

# print(times(2, 4))

# x = times
# print(x(2, 10))

# x = times(2, 4)
# print(x)

# print(times('NI', 4))


# def intersect(seq1, seq2):
#     res = []
#     for x in seq1:
#         if x in seq2:
#             res.append(x)
#     return res

# s1 = 'SPAM'
# s2 = "SCAM"
# print(intersect(s1, s2))

# def intersect(seq1, seq2):
#     res = []
#     for x in seq1:
#         if x in seq2:
#             res.append(x)
#     print(res)
#     return res

# intersect('rog', 'rob')

# x = intersect([1, 2, 3], (1, 4))
# print(x)

#-------------------------------------------------------------------------------

# X = 99
# def f1():
#     X = 88
#     def f2():
#         print(X)
#     f2()
# f1()

# X = 99
# def f1():
#     X = 88
#     f2()

# def f2():
#     print(X)

# f1()


# X = 99
# def f1():
#     X = 88
#     f2(X)

# def f2(X):
#     print(X)

# f1()


# def f1():
#     X = 88
#     def f2():
#         print(X)
#     return f2

# action = f1()
# action()

#----------------------------------------

# def maker(N):
#     def action(X):
#         return X ** N
#     return action

# f = maker(2)
# print(f)

# print(f(3))
# print(f(4))

# g = maker(3)
# print(g(3))
# print(g(4))

# def maker(N):
#     return lambda X: X ** N
# h = maker(3)
# print(h(4))

# def f1():
#     x = 88
#     f2(x)
# def f2(x):
#     print(x)

# f1()
# f2(10)


# def func():
#     x =  4
#     action = (lambda n: x ** n)
#     return action
# x = func()
# print(x(2))


# def func():
#     x =  4
#     action = (lambda n, x=x: x ** n)
#     return action
# x = func()
# print(x(2))


# def makeActions():
#     acts = []
#     for i in range(5):
#         acts.append(lambda x: i ** x)
#     return acts

# acts = makeActions()
# print(acts[0])
# print(acts[0](2))
# print(acts[0](4))
# print(acts[1](2))
# print(acts[2](2))

# def makeActions():
#     acts = []
#     for i in range(5):
#         acts.append(lambda x, i=i: i ** x)
#     return acts

# acts = makeActions()
# print(acts[0](2))
# print(acts[1](2))
# print(acts[2](2))

#-------------------------------------------

# def tester(start):
#     state = start
#     def nested(label):
#         print(label, state)
#     return nested
# F = tester(0)
# F('spam')


# def tester(start):
#     state = start
#     def nested(label):
#         print(label, state)
#         state += 1
#     return nested
# F = tester(0)
# F('spam')

# def tester(start):
#     state = start
#     def nested(label):
#         nonlocal state
#         print(label, state)
#         state += 1
#     return nested
# F = tester(0)
# F('spam')
# F.state           #error

# def tester(start):
#     global state
#     state = start

#     def nested(label):
#         global state
#         print(label, state)
#         state += 1
#     return nested

# F = tester(0)
# F('spam')
# print(state)
# F('eggs')
# G = tester(42)
# G('toast')
# F('ham')

# class tester:
#     def __init__(self, start):
#         self.state = start
#     def nested(self, label):
#         print(label, self.state)
#         self.state += 1
# F = tester(0)
# F.nested('spam')
# F.nested('ham')

# G = tester(42)
# G.nested('bacon')
# F.nested('eggs')

# class tester:
#     def __init__(self, start):
#         self.state = start
#     def __call__(self, label):
#         print(label, self.state)
#         self.state += 1
# H = tester(99)
# H('juice')
# H('pancakes')


# def tester(start):
#     def nested(label):
#         print(label, nested.state)

#         nested.state += 1
#     nested.state = start
#     return nested

# F = tester(0)
# F.lol = 100000
# print(F.lol)
# F('spam')
# F('ham')
# print(F.state)

#-----------------------------------

# def f(a):
#     a = 99
# b = 88
# f(b)
# print(b)


# def changer(a, b):
#     a = 2
#     b[0] = 'spam'
# X = 1
# L = [1, 2]
# changer(X, L)
# print(X, L)


# def multiple(x, y):
#     x = 2
#     y = [3, 4]
#     return x, y
# X = 1
# L = [1, 2]
# X, L = multiple(X, L)
# print(X, L)
# print(X)
# print(L)

# def f(a, b, c): print(a,b,c)
# f(1,2,3)
# # f(c=3, b=2, a=1)
# # f(c=1, b=2, a=3)
# f(1, c=3, b=2)
# # f(c=3, b=2, 1)                #error
# def f(a= 1, b=2, c=3): print(a,b,c)
# f(4,5)
# def f(a, b=2, c=3): print(a,b,c)
# f(1,3)

# def f(*args): print(args)
# f()
# f(1)
# f(1, 2, 3, 4)
# def f(a, *args): print(args, a)
# f(1232131231, 1, 2, 3, [1,2,3])

# def f(**args): print(args)
# f()
# f(a=1, b=2)

# def f(a, *pargs, **kargs): print(a, pargs, kargs)
# f(1, 2, 3, x=1, y=2)

# def func(a, b, c, d): print(a,b, c, d)
# args = (1, 2)
# args += (3, 4)
# func(*args)

# args = {'a': 1, 'b': 2, 'c': 3}
# args['d'] = 4
# func(**args)

# func(*(1, 2), **{'d': 4, 'c':3})
# func(1, *(2,3), **{'d':4})
# func(1, *(2, 3), d=4)
# func(1, *(2,), c=3, **{'d':4})

# func((1,2), *(1,2), 10)
# func(*(1,2), 10, **{'d': 2})

# def knowly(a, *b, c):
#     print(a, b, c)
# knowly(1, 2, c=3)
# knowly(a=1, c=3)
# knowly(1, 2, 3)

# def knowly(a, *, b, c):
#     print(a, b, c)
# knowly(1, c=3, b=2)
# knowly(c = 3, b=2, a=1)
# len(1, 2, 3)

# def knowly(a, *, b='spam', c='ham'):
#     print(a, b, c)

# knowly(1)
# knowly(1, c=3)
# knowly(a=1)
# knowly(c=3, b=2, a=1)
# knowly(1,2)


# def f(a, *b, **d, c=6): print(a,b,c,d) #ошибка
# def f(a, *b, c=6, **d): print(a, b, c, d)
# f(1,2,3,x = 4, y =5)
# f(1,2,3,x = 4, y =5,  c=7)
# f(1, *(2, 3), **dict(x=4, y=5))
# f(1, *(2,3), **dict(x=4, y=5), c=7)
# f(1, *(2, 3) , **dict(x=4, y=5, c=7))


#------------------------------------------
# def min1(*args):
#     res = args[0]
#     for arg in args[1:0]:
#         if arg < res:
#             res = arg
#     return res

# def min2(first, *rest):
#     for arg in rest:
#         if arg < first:
#             first = arg
#     return first

# def min3(*args):
#     tmp = list(args)
#     tmp.sort()
#     return tmp[0]

# print(min1(3, 4, 1, 2))
# print(min2("bb", 'aa', 'aa'))
# print(min3([2,2], [1,1], [3,3]))

# def minmax(test, *args):
#     res = args[0]
#     for arg in args[1:]:
#         if test(arg, res):
#             res = arg
#     return res

# def lessthan(x, y): return x < y
# def grtrthan(x, y): return x > y

# print(minmax(lessthan, 4, 2, 1, 5, 6, 3))
# print(minmax(grtrthan, 4, 2, 1, 5, 6, 3))

# from inter2 import intersect, union

# s1, s2, s3 = "SPAM", "SCAM", "SLAM"

# print(intersect([1,2,3], (1,4)))
# print(intersect(s1, s2), union(s1,s2))


# def tester(func, items, trace = True):
#     for i in range(len(items)):
#         items = items[1:] + items[:1]
#         if trace: print(items)
#         print(sorted(func(*items)))

# tester(intersect, ('a', 'abcdefg', 'abdst', 'albmncd'))
# tester(union, ('a', 'abcdefg', 'abdst', 'albmcnd'), False)
# tester(intersect,('ba', 'abcdefg', 'abdst', 'albmcnd'), False)


# print(intersect([1, 2, 1, 3], (1, 1, 4)))
# print(union([1,2,1,3], (1,1,4)))
# tester(intersect,('ababa', 'abcdefga', 'aaaab'), False)

#-------------------------------------------------------------------------------------

# def mysum(L):
#     if not L:
#         return 0
#     else:
#         return L[0] + mysum(L[1:])
# print(mysum([1,2,3,4,5]))


# def mysum(L):
#     return 0 if not L else L[0] + mysum(L[1:])

# def mysum(L):
#     return L[0] if len(L) == 1 else L[0] + mysum(L[1:])

# def mysum(L):
#     first, *rest = L
#     return first if not rest else first + mysum(rest)

# print(mysum([1]))
# print(mysum([1,2,3,4,5]))
# print(mysum(('s', 'p', 'a', 'm')))
# print(mysum(['spam', 'ham', 'eggs']))

# def mysum(L):
#     if not L: return 0
#     return nonempty(L)

# def nonempty(L):
#     return L[0] + mysum(L[1:])
# print(mysum([1.1, 2.2, 3.3, 4.4]))

# L = [1,2,3,4,5]
# sum = 0
# while L:
#     sum += L[0]
#     L = L[1:]
# print(sum)

# L = [1,2,3,4,5]
# sum = 0
# for x in L: sum += x
# print(sum)

# def sumtree(L):
#     tot = 0
#     for x in L:
#         if not isinstance(x, list):
#             tot += x
#         else:
#             tot += sumtree(x)
#     return tot
# L = [1, [2, [3,4], 5], 6, [7,8]]
# print(sumtree(L))

# def sumtree(L):
#     tot = 0
#     items = list(L)
#     while items:
#         front = items.pop(0)
#         if not isinstance(front, list):
#             tot += front
#         else:
#             items.extend(front)
#     return tot

# L = [1, [2, [3,4], 5], 6, [7,8]]
# print(sumtree(L))


# def sumtree(L):
#     tot = 0
#     items = list(L)
#     while items:
#         front = items.pop(0)
#         if not isinstance(front, list):
#             tot += front
#         else:
#             items[:0] = front
#     return tot

# L = [1, [2, [3,4], 5], 6, [7,8]]
# print(sumtree(L))

#-----------------------------------------------

# def echo(message):
#     print(message)
# echo('Direct call')
# x = echo
# x('Indirect call!')

# def indirect(func, arg):
#     func(arg)
# indirect(echo, 'Argument call!')

# schedule = [(echo, 'Spam'), (echo, 'Ham!')]
# for(func, arg) in schedule:
#     func(arg)

# def make(label):
#     def echo(message):
#         print(label + ':' + message)
#     return echo
# F = make('Spam')
# F('Ham!')
# F('Eggs!')

#--------------------------------------------------------

# def func(a):
#     b = 'spam'
#     return b * a
# print(func(8))
# print(func.__name__)
# print(dir(func))
# print(func.__code__)
# print(func.__code__.co_varnames)
# print(func.__code__.co_argcount)


# def func(a):
#     b = 'spam'
#     return b * a

# print(func)
# func.count = 0
# func.count += 10
# print(func.count)

# func.handles = 'Button-Press'
# print(func.handles)
# print(dir(func))

#-----------------------------------------------
# def f(): pass
# print(dir(f))
# len(dir(f))
# print([x for x in dir(f) if not x.startswith('__')])

#------------------------------------------

# def func(a: 'spam', b: (1,10), c: float) -> int:
#     return a + b + c
# print(func(1,2,10.1))
# print(func.__annotations__)

# def func(a: 'spam', b, c: 99):
#     return a + b + c
# print(func(1, 2, 3))
# print(func.__annotations__)
# for arg in func.__annotations__:
#     print(arg, '=>', func.__annotations__[arg])


# def func(a: 'spam' =  4, b: (1,10)= 5, c: float = 6) -> int:
#     return a + b + c

# print(func(1,2,3))
# print(func(1, c=10))
# print(func.__annotations__)


#----------------------------------------------------------
# def func(x,y,z): return x + y + z
# print(func(2,3,4))

# f = lambda x, y, z: x + y + z
# print(f(2,3,4))

# x = (lambda a= "free", b='fie': a+b)
# print(x('wee'))


# def knigts():
#     title = 'Sir'
#     action = (lambda x: title + ' ' + x)

#     return action

# act = knigts()
# msg = act('robin')
# print(msg)

# L = [lambda x: x ** 2,
#      lambda x: x ** 3,
#      lambda x: x ** 4]

# for f in L:
#     print(f(2))
# print(L[0](3))


# key = 'got'
# print({'already': (lambda: 2 + 2),
#  'got': (lambda: 2 * 4),
#  'one': (lambda: 2 ** 6)}[key]())


# func = {'already': (lambda: 2 + 2),
#  'got': (lambda: 2 * 4),
#  'one': (lambda: 2 ** 6)}

# print(func[key]())

# def f1(): return 2+2
# def f2(): return 2 * 4
# def f3(): return 2 ** 6

# key = 'one'
# print({'arleady': f1, 'got': f2, 'one': f3}[key]())

# lower = (lambda x, y: x if x < y else y)
# print(lower('bb', 'aa'))
# print(lower('aa', 'bb'))

# import sys
# showall = lambda x: list(map(sys.stdout.write, x))
# t = showall(['spam\n', 'toast\n', 'eggs\n'])

# showall = lambda x: [sys.stdout.write(line) for line in x]
# t = showall(('bright\n', 'side\n', 'of\n', 'life\n'))

# showall = lambda x: [print(line, end='') for line in x]
# showall = lambda x: print(*x, sep='', end='')


# def action(x):
#     return (lambda y: x + y)

# act = action(99)
# print(act)
# print(act(2))

# action = (lambda x: (lambda y: x + y))
# act = action(99)
# print(act(3))
# print(((lambda x: (lambda y: x + y)) (99)) (4))

# import sys
# from tkinter import Button, mainloop
# x = Button(
#     text= 'Press me',
#     command=(lambda:sys.stdout.write('Spam\n')))
# x.pack()
# mainloop()

#------------------------------------------------------------
# counters = [1,2,3,4]
# updated = []
# for x in counters:
#     updated.append(x + 10)
# print(updated)

# def inc(x): return x + 10
# print(list(map(inc, counters)))
# print(tuple(map(inc, counters)))

# print(list(map((lambda x: x + 10), counters)))

# def mymap(func, seq):
#     res = []
#     for x in seq: res.append(func(x))
#     return res

# print(list(map(inc, [1,2,3])))
# print(mymap(inc, [1,2,3]))

# print(pow(3, 4))
# print(list(map(pow, [1,2,3], [2,3,4])))

# print(list(map(inc, [1,2,3,4])))
# print([inc(x) for x in [1,2,3,4]])

#--------------------------------------------------

# print(list(range(-5, 5)))
# print(list(filter((lambda x: x > 0), range(-5, 5))))

# res = []
# for x in range(-5, 5):
#     if x > 0:
#         res.append(x)
# print(res)

# print([x for x in range(-5, 5) if x > 0])

# from functools import reduce
# print(reduce((lambda x, y: x + y), [1,2,3,4]))
# print(reduce((lambda x, y: x * y), [1,2,3,4]))

# L = [1,2,3,4]
# res = L[0]
# for x in L[1:]:
#     res = res + x
# print(res)

# def myreduce(function, sequence):
#     tally = sequence[0]
#     for next in sequence[1:]:
#         tally = function(tally, next)
#     return tally

# print(myreduce((lambda x, y: x + y), [1, 2, 3, 4, 5]))
# print(myreduce((lambda x, y: x * y), [1, 2, 3, 4, 5]))

# import operator, functools
# functools.reduce(operator.add, [2,4,6])
# functools.reduce((lambda x, y: x + y), [2,4,6])


#------------------------------------------------------------
# res = []
# for x in 'spam':
#     res.append(ord(x))
# print(res)

# res = list(map(ord, 'spam'))
# print(res)

# res = [ord(x) for x in 'spam']
# print(res)

# print([x ** 2 for x in range(10)])
# print(list(map(lambda x: x ** 2, range(10))))

# print([x for x in range(5) if x % 2 == 0])
# print(list(filter((lambda x: x % 2 == 0), range(5))))

# res = []
# for x in range(5):
#     if x % 2 == 0:
#         res.append(x)
# print(res)

# print([x ** 2 for x in range(10) if x % 2 == 0])
# print(list(map((lambda x: x ** 2), filter(lambda x: x % 2 == 0, range(10)))))

# res = [x + y for x in [0, 1, 2] for y in [100,200,300]]
# print(res)

# res = []
# for x in [0,1,2]:
#     for y in [100, 200, 300]:
#         res.append(x + y)
# print(res)

# print([x+y for x in 'spam' if x in 'sm' for y in 'SPAM' if y in ('P', 'A')])

# print([x + y + z for x in 'spam' if x in 'sm'
#        for y in 'SPAM' if y in ('P', 'A')
#        for z in '123' if z > '1'])

# print([(x, y) for x in range(5) if x % 2 == 0 for y in range(5) if y % 2 == 1])

# res = []
# for x in range(5):
#     if x % 2 == 0:
#         for y in range(5):
#             if y % 2 == 1:
#                 res.append((x, y))
# print(res)

# for x in range(5):
#     if x % 2 == 0:
#         for y in range(5):
#             if y % 2 == 1:
#                print((x, y), end=', ')

# M = [[1,2,3], [4,5,6], [7,8,9]]
# print(M[1], M[1][2])

# print([row[1] for row in M])
# print([M[row][1] for row in (0,1,2)])

# for i in range(len(M)):
#     print(M[i][1], end=' ')

# print([M[i][i] for i in range(len(M))])

# print([M[i][len(M)-1-i] for i in range(len(M))])

# L = [[1,2,3], [4,5,6]]
# for i in range(len(L)):
#     for j in range(len(L[i])):
#         L[i][j] += 10
# print(L)

# print([col + 10 for row in M for col in row])
# print([[col + 10 for col in row] for row in M])
# print([[col + 10 for row in M for col in  row]])

# res = []
# for row in M:
#     for col in row:
#         res.append(col + 10)
# print(res)

# res = []
# for row in M:
#     tmp = []
#     for col in row:
#         tmp.append(col + 10)
#     res.append(tmp)


# print([[col + 10 for col in row] for row in M])


# M = [[1,2,3], [4,5,6], [7,8,9]]
# N = [[2,2,2], [3,3,3], [4,4,4]]

# print([M[row][col] * N[row][col] for row in range(3) for col in range(3)])
# print([[M[row][col] * N[row][col] for col in range(3)] for row in range(3)])
# print([[M[row][col] * N[row][col] for row in range(3)] for col in range(3)])

# res = []
# for row in range(3):
#     tmp = []
#     for col in range(3):
#         tmp.append(M[row][col] * N[row][col])
#     res.append(tmp)
# print(res)

# res = []
# for row in range(3):
#     tmp = []
#     for col in range(3):
#         tmp.append(M[row][col] * N[row][col])
#         print(tmp)
#         res.append(tmp)
# print(res)



# print([[col1 * col2 for (col1, col2) in zip(row1, row2)] for (row1, row2) in zip(M,N)])

# res = []
# for (row1, row2) in zip(M, N):
#     tmp = []
#     for (col1, col2) in zip(row1, row2):
#         tmp.append(col1 * col2)
#     res.append(tmp)
# print(res)

#------------------------------------
# print(open('myfile.txt').readlines())
# print([line.rstrip() for line in open('myfile.txt').readlines()])
# print([line.rstrip() for line in open('myfile.txt')])
# print(list(map((lambda line: line.rstrip()), open('myfile.txt'))))
# print(list(map((lambda line: line.rstrip()), open('myfile.txt').readlines())))

# listoftuple = [('bob', 35, 'mgr'), ('sue', 40, 'dev')]
# print([age for (name, age, job) in listoftuple])
# print(list(map((lambda row: row[1]), listoftuple)))

#--------------------------------------------------------

# def gensquares(N):
#     for i in range(N):
#         yield i ** 2

# for i in gensquares(5):
#     print(i, end=' : ')

# x = gensquares(4)
# print(x)
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# # print(next(x)) error

# for i in gensquares(5):
#     print(i, end=' : ')


# def buildsquares(n): 
#     res = []
#     for i in range(n): res.append(i ** 2)
#     return res

# for x in buildsquares(5): print(x, end= ' : ')
# print()
# for x in [n ** 2 for n in range(5)]:
#     print(x, end=' : ')
# print()
# for x in map((lambda n: n ** 2), range(5)):
#     print(x, end= ' : ')

# def ups(line):
#     for sub in line.split(','):
#         yield sub.upper()

# print(tuple(ups('aaa,bbb,ccc')))
# print({i: s for(i,s) in enumerate(ups('aaa,bbb,ccc'))})


# def gen():
#     for i in range(5):
#         X = yield i
#     print(X)
# G = gen()
# # print(next(G))
# # print(G.send(77))
# # print(G.send(88))
# # print(next(G))
# next(G)
# G.send(100)
# next(G)
# next(G)
# next(G)
# G.send(200)

# print([x ** 2 for x in range(4)])
# print((x ** 2 for x in range(4)))
# print(list(x ** 2 for x in range(4)))
# print([(x ** 2 for x in range(4))])


# G = (x ** 2 for x in range(4))
# print(iter(G) is G)

# print(next(G))
# print(next(G))
# print(next(G))
# print(next(G))
# print(next(G))

# for num in (x ** 2 for x in range(4)):
#     print('%s, %s' % (num, num / 2.0))

# print(''.join(x.upper() for x in 'aaa,bbb,ccc'.split(',')))
# a, b, c = (x + '\n' for x in 'aaa,bbb,ccc'.split(','))
# print(a,c)

# l, *o = (x + '\n' for x in 'aaa,bbb,ccc'.split(','))
# print(o)

# print(sum(x ** 2 for x in range(4)))
# print(sorted(x ** 2 for x in range(4)))
# print(sorted((x ** 2 for x in range(4)), reverse=True))
# print(sorted([x ** 2 for x in range(4)], reverse=True))


# print(list(map(abs, (-1, -2, 3, 4))))
# print(list(abs(x) for x in (-1, -2, 3, 4)))
# print([abs(x) for x in (-1, -2, 3, 4)])
# print(list(map(lambda x: x * 2, (1,2,3,4))))
# print(list(x * 2 for x in (1,2,3,4)))
# print([x * 2 for x in (1,2,3,4)])


# line = 'aaa,bbb,ccc'
# print(''.join([x.upper() for x in line.split(',')]))
# print(''.join(x.upper() for x in line.split(',')))
# print(''.join(map(str.upper, line.split(','))))
# print(''.join(x.upper() * 2 for x in line.split(',')))
# print(''.join(map(lambda x: x.upper() * 2, line.split(','))))

# print([x * 2 for x in [abs(x) for x in (-1, -2, 3, 4)]])
# print(list(map(lambda x: x * 2, map(abs, (-1, -2, 3, 4)))))
# print(list(x * 2 for x in (abs(x) for x in (-1,-2, 3, 4))))

# import math
# print(list(map(math.sqrt, (x ** 2 for x in range(4)))))
# print(list(map(abs, map(abs, map(abs, (-1, 0, 1))))))
# print(list(abs(a) for a in (abs(f) for f in (abs(x) for x in(-1, 0, 1)))))

# line = 'aa bbb c'
# print(''.join(x for x in line.split() if len(x) > 1))
# print(''.join(filter(lambda x: len(x) > 1, line.split())))

# print(''.join(x.upper() for x in line.split() if len(x) > 1))
# print(''.join(map(str.upper, filter(lambda x: len(x) > 1, line.split()))))

# print(''.join(x.upper() for x in line.split() if len(x) > 1))

# res = ''
# for x in line.split():
#     if len(x) > 1:
#         res += x.upper()
# print(res)

# G = (c * 4 for c in 'SPAM')
# print(list(G))
# print(list(G))

# def timesfour(S):
#     for c in S:
#         yield c * 4
# G = timesfour('spam')
# print(list(G))
# print(list(G))

# print(list(timesfour('SPAM')))
# print(list(timesfour('SPAM')))


# G = (c * 4 for c in 'SPAM')
# I = iter(G)
# print(next(I))
# print(next(I))

# line = 'aa bbb c'
# print(''.join(x.upper() for x in line.split() if len(x)> 1))

# def gensub(line):
#     for x in line.split():
#         if len(x) > 1:
#             yield x.upper()
# print(''.join(gensub(line)))

# G = (print(c * 4 )for c in 'SPAM')
# I1 = iter(G)
# next(I1)
# next(I1)
# I2 = iter(G)
# next(I2)
# next(G)


# def timesfour(S):
#     for c in S:
#         yield print(c * 4)
# G = timesfour('spam')
# print(iter(G) is G)
# I1, I2 = iter(G), iter(G)
# next(I1)
# next(I1)
# next(I2)

# L = [1,2,3,4]
# I1, I2 = iter(L), iter(L)
# print(next(I1))
# print(next(I1))
# print(next(I2))

# del L[2:]
# next(I1)

#--------------------
# def both(N):
#     for i in range(N): yield i
#     for i in (x ** 2 for x in range(N)): yield i
# print(list(both(5)))

# def both(N):
#     yield from range(N)
#     yield from (x ** 2 for x in range(N))

# print(list(both(5)))
# print(' : '.join(str(i) for i in both(5)))

#------------------------------------------

# D = {'a': 1, 'b': 2, 'c': 3}
# x = iter(D)
# print(next(x))
# print(next(x))

# for key in D:
#     print(key, D[key])


# import os
# for (root, subs, files) in os.walk('.'):
#     for name in files:
#         if name.startswith('call'):
#             print(root, name)

# def f(a,b,c): print('%s, %s, and %s' % (a,b,c))
# f(0,1,2)
# f(*range(3))
# f(*(i for i in range(3)))

# def f(a,b,c): print('%s, %s, and %s' % (a,b,c))
# D = dict(a='Bob', b='dev', c=40.5) 
# print(D)
# f(a='Bob', b='dev', c=40.5)
# f(**D)
# f(*D)
# f(*D.values())
# f(*D.items())

# for x in 'spam' : print(x.upper(), end=' ')
# list(print(x.upper(), end=' ') for x in 'spam')
# print(*(x.upper() for x in 'spam'))

#--------------------------------------
# L, S = [1,2,3], 'spam'
# for i in range(len(S)):
#     S = S[1:] + S[:1]
#     print(S, end=' ')

# for i in range(len(L)):
#     L = L[1:] + L[:1]
#     print(L, end=' ')


# def scramble(seq):
#     res = []
#     for i in range(len(seq)):
#         res.append(seq[i:] + seq[:i])
#     return res
# print(scramble('spam'))

# def scramble(seq):
#     return [seq[i:] + seq[:i] for i in range(len(seq))]
# print(scramble('spam'))

# for x in scramble((1,2,3)):
#     print(x, end=' ')

# def scramble(seq):
#     for i in range(len(seq)):
#         seq = seq[1:] + seq[:1]
#         yield seq

# def scramble(seq):
#     for i in range(len(seq)):
#         yield seq[i:] + seq[:i]

# print(list(scramble('spam')))
# print(*(scramble('spam')))
# print(next(scramble('spam')))

# print(list(scramble((1,2,3))))
# print(*(scramble((1,2,3))))

# for x in scramble((1,2,3)):
#     print(x, end=' ')

# S = 'spam'
# G = (print(S[i:] + S[:i], end=' ') for i in range(len(S)))
# L = list(G)
# print(L)

# S = 'spam'
# G = (S[i:] + S[:i] for i in range(len(S)))
# L = list(G)
# print(L)

# S = 'spam'
# F = lambda seq: (seq[i:] + seq[:i] for i in range(len(seq)))
# print(F(S))
# print(list(F(S)))
# print(list(F([1,2,3])))
# L = F(S)
# print(next(L))
# print(next(L))
# print(next(L))
# print(next(L))

# for x in F((1,2,3)):
#     print(x, end=' ')


# from scramble import scramble
# from inter2 import intersect, union

# def tester(func, items, trace=True):
#     for args in scramble(items):

#         if trace: print(args)
#         print(sorted(func(*args)))
# tester(intersect, ('aab', 'abcde', 'ababab'))

# print(*('aab', 'abcde', 'ababab'))

# tester(intersect, ([1,2], [2,3.4], [1,6,2,7,3]), False)
# tester(intersect, ([3,1,2,], [2,3,4], [1,6,2,7,3]))

#-----------------------------------------------------------
# from scramble import scramble
# from permute import permute1, permute2
# print(list(scramble('abc')))

# print(permute1('abc'))
# print(list(permute2('abc')))

# G = permute2('abc')
# print(next(G))
# print(next(G))
# print(next(G))
# print(next(G))
# print(next(G))
# print(next(G))
# # print(next(G))

# for x in permute2('abc'): print(x)

# print(permute1('spam') == list(permute2('spam')))
# print(len(list(permute2('spam'))), len(list(scramble('spam'))))
# L = permute2('spam')
# print(len(next(L)), len((permute1('spam'))))
# print(len(next(permute2('spam'))), len(permute1('spam')))

# print(list(scramble('spam')))
# print(list(permute2('spam')))

#---------------------------------------

# import math
# print(math.factorial(10))
# from permute import permute1, permute2
# seq = list(range(10))
# p1 = permute1(seq)
# # print(len(p1,) , p1[0], p1[1])

# p2 = permute2(seq)
# # print(next(p2))
# # print(next(p2))

# p2 = list(permute2(seq))
# print(p1 == p2)

#------------------------------------

# S1 = 'abc'
# S2 = 'xyz123'
# print(list(zip(S1, S2)))
# print(list(zip([-2,-1,0,1,2])))
# print(list(zip([1,2,3], [2,3,4,5])))

# print(list(map(abs, [-2, -1, 0, 1, 2])))
# print(list(map(pow, [1,2,3], [2,3,4,5])))

# print(list(map(lambda x, y: x + y, open('script2.py'), open('script2.py'))))

# print([x + y for (x,y) in zip(open('script2.py'), open('script2.py'))])


# def mymap(func, *seqs):
#     res = []
#     for args in zip(*seqs):
#         res.append(func(*args))
#     return res
# print(mymap(abs, [-2, -1, 0, 1, 2]))
# print(mymap(pow, [1,2,3], [2,3,4,5]))


# def mymap(func, *seqs):
#    return [func(*args) for args in zip(*seqs)]

# print(mymap(abs, [-2,-1, 0, 1, 2]))
# print(mymap(pow, [1,2,3], [2,3,4,5]))

# def mymap(func, *seqs):
#     for args in zip(*seqs):
#         yield func(*args)

# print(list(mymap(abs, [-2,-1, 0, 1, 2])))
# print(list(mymap(pow, [1,2,3], [2,3,4,5])))


# def mymap(func, *seqs):
#     return (func(*args) for args in zip(*seqs))

# print(list(mymap(abs, [-2,-1, 0, 1, 2])))
# print(list(mymap(pow, [1,2,3], [2,3,4,5])))

# def myzip(*seqs):
#     seqs = [list(S) for S in seqs]
#     res = []
#     while all(seqs):
#         res.append(tuple(S.pop(0) for S in seqs))
#     return res

# def mymapPad(*seqs, pad=None):
#     seqs = [list(S) for S in seqs]
#     res = []
#     while any(seqs):
#         res.append(tuple((S.pop(0) if S else pad) for S in seqs))
#     return res

# S1, S2 = 'abc', 'xyz123'
# print(myzip(S1,S2))
# print(mymapPad(S1,S2))
# print(mymapPad(S1,S2, pad=99))

#-----------------------------
# def myzip(*seqs):
#     seqs = [list(S) for S in seqs]
#     while all(seqs):
#         yield tuple(S.pop(0) for S in seqs)

# def mymapPad(*seqs, pad=None):
#     seqs = [list(S) for S in seqs]
#     while any(seqs):
#         yield tuple((S.pop(0) if S else pad) for S in seqs)

# S1, S2 = 'abc', 'xyz123'
# print(list(myzip(S1, S2)))
# print(list(mymapPad(S1, S2, pad=99)))

#--------------------------------------

# def myzip(*seqs):
#     minlen = min(len(S) for S in seqs)   #я как понимаю мин эт функция которая вбирает в себя значени и выдает меньшее с максом наоборот
#     return [tuple(S[i] for S in seqs) for i in range(minlen)]

# def mymapPad(*seqs, pad=None):
#     maxlen = max(len(S) for S in seqs)
#     index = range(maxlen)                         #зачем эь лишняя строка могли в списке включения эт записать
#     return [tuple((S[i] if len(S) > i else pad) for S in seqs) for i in index]

# S1, S2 = 'abc', 'xyz123'
# print(myzip(S1,S2))
# print(mymapPad(S1,S2))
# print(mymapPad(S1,S2, pad=99))

#-------------------------------------------------------------------------------------

# def myzip(*seqs):
#     minlen = min(len(S) for S in seqs)
#     return (tuple(S[i] for S in seqs) for i in range(minlen))
# S1, S2 = 'abc', 'xyz123'
# print(list(myzip(S1,S2)))

# def myzip(*args):
#     iters = list(map(iter, args))
#     while iters:
#         res = [next(i) for i in iters]
#         yield tuple(res)
# print(list(myzip('abc', 'lmnop'))) //не акутально для 3.7
#-------------------------------------------------------------------------------

# print([x * x for x in range(10)])
# print((x * x for x in range(10)))
# print({x * x for x in range(10)})
# print({x : x * x for x in range(10)})

# (X for X in range(5))
# X                             #ошибка 

# X = 99
# [X for X in range(5)]         #локализует включения
# print(X)
 
# Y = 99
# for Y in range(5): pass         #операторы циклов не локализуют
# print(Y)

# X = 'aaa'
# def func () :
#     Y ='bbb'
#     X = 'sss'
#     print (''.join(Z for Z in X + Y)) 

# func()
# print(X)

#----------------------------

# print({x * x for x in range(10)})
# print({x: x * x for x in range(10)})
# print(set(x * x for x in range(10)))
# print(dict((x, x * x)for x in range(10)))

# res = set()
# for x in range(10):
#     res.add(x * x)
# print(res)
# print(x)

# res = {}
# for x in range(10):
#     res[x] =  x * x
# print(res)
# print(x)

# G = ((x, x * x) for x in range(10))
# print(next(G))
# print(next(G))

# print([x * x for x in range(10) if x % 2 == 0])
# print({x * x for x in range(10) if x % 2 == 0})
# print({x : x * x for x in range(10) if x % 2 == 0})

# print([x + y for x in [1,2,3] for y in [4,5,6]])
# print({x + y for x in [1,2,3] for y in [4,5,6]})
# print({x: y for x in [1,2,3] for y in [4,5,6]})
# print({x: x + y for x in [1,2,3] for y in [4,5,6]})

# print({x + y for x in 'ab' for y in 'cd'})
# print({x + y: (ord(x), ord(y)) for x in 'ab' for y in 'cd'})
# print({k * 2 for k in ['spam', 'ham', 'suasage'] if k[0] == 's'})
# print({k.upper(): k * 2 for k in ['spam', 'ham', 'suasage'] if k[0] == 's'})

# print(next((x for x in 'lol')))
# print([next((x for x in 'lol'))])
# print([x for x in 'lol'])

#-------------------------------------------------------

# from timer0 import timer
# print(timer(pow, 2, 1000))
# print(timer(str.upper, 'spam'))

#-------------------------------------------

# import timer
# print(timer.total(1000, pow, 2, 1000)[0])
# print(timer.total(1000, str.upper, 'spam'))
# print(timer.bestof(1000, str.upper, 'spam'))
# print(timer.bestof(1000, pow, 2, 1000000)[0])
# print(timer.bestof(50, timer.total, 1000, str.upper, 'spam'))
# print(timer.bestoftotal(50, 1000, str.upper, 'spam'))

#--------------------------------------------------------------

# import sys, timer2, timeseqs2
# for test in (timeseqs2.forLoop, timeseqs2.listComp, timeseqs2.mapCall, timeseqs2.genExpr, timeseqs2.genFunc):
#     (total, result) = timer2.bestoftotal(test, _reps1=5, _reps=1000)
#     print('%-9s: %.5f => [%s...%s]' % (test.__name__, total, result[0], result[-1]))

# print('%-9s: %.5f => [%s...%s]' % (test.__name__, total, result[0], result[-1]))


from timer2 import total, bestof, bestoftotal
# print(total(pow,2,1000)[0])
# print(total(pow, 2, 1000, _reps=1000)[0])
# print(total(pow, 2, 1000, _reps=1000000)[0])
# print(bestof(pow, 2, 10000)[0])
# print(bestof(pow, 2, 100000, _reps=30)[0])

# print(bestoftotal(str.upper, 'spam', _reps1=30, _reps=1000))
# print(bestof(total, str.upper, 'spam', reps=30))

# def spam(a,b,c,d): return (a+b+c+d)

# print(total(spam, 1, 2, c=3, d=4, _reps=1000))
# print(total(spam, 1, 2, 3, 4, _reps=1000))

# print(bestof(spam, 1, 2, c=3, d=4, _reps=1000))

# print(bestoftotal(spam, 1, 2, c=3, d=4, _reps1=1000, _reps=1000))

# print(bestoftotal(spam, *(1,2),  _reps1=1000, _reps=1000, **dict(c=3, d=4)))

#-------------------------------------------------------

# import timeit
# # print(min(timeit.repeat(stmt="[x ** 2 for x in range(1000)]", number=1000, repeat=5)))

# print(min(timeit.repeat(number=10000, repeat=3, stmt="L = [1,2,3,4,5]\nfor i in range(len(L)): L[i] += 1")))

# print(min(timeit.repeat(number=10000, repeat=3,
#                         stmt="L = [1,2,3,4,5]\ni=0\nwhile i < len(L):\n\tL[i] += 1\n\ti+=1")))

# print(min(timeit.repeat(number=10000, repeat=3, stmt="L = [1, 2, 3, 4, 5]\nM= [x + 1 for x in L]")))

#---------------------------------------------------

# from timeit import repeat
# print(min(repeat(number=1000, repeat=3,
#             setup='from mins import min1, min2, min3\n'
#               'vals=list(range(1000))',
# stmt= 'min3(*vals)')))

#------------------------------------------

# import timeit
# print(timeit.timeit(stmt='[x ** 2 for x in range(1000)]', number=1000))
# print(timeit.timeit(stmt='(x ** 2 for x in range(1000))', number=1000))
# print(timeit.timeit(stmt='{x ** 2 for x in range(1000)}', number=1000))

# print(timeit.Timer(stmt='[x ** 2 for x in range(1000)]').timeit(1000))
# print(timeit.repeat(stmt='[x ** 2 for x in range(1000)]', number=1000, repeat=3))

# def testcase():
#     y = [x ** 2 for x in range(1000)]
# print(min(timeit.repeat(stmt=testcase, number=1000, repeat=3)))

#------------------------------------------------------------------

# X = 99
# def selector():
#     import __main__
#     print(__main__.X)
#     X = 88
#     print(X)
# selector()
# print(X)

#------------------------------

# def saver(x=[]):
#     x.append(1)
#     print(x)

# saver([2])
# saver()
# saver()
# saver()

# def saver(x=None):
#     if x is None:
#         x = []
#     x.append(1)
#     print(x)

# saver([2])
# saver()
# saver()

# def saver():
#     saver.x.append(1)
#     print(saver.x)

# saver.x= []
# saver()
# saver()

# def proc(x):
#     print(x)

# x = proc('testing 123...')
# proc(x)

#---------------------------------

# import changer
# changer.printer()

#---------------------------------

class FirstClass:
    def setdata(self, value):
        self.data = value
    def display(self):
        print(self.data)

# x = FirstClass()
# y = FirstClass()


# x.setdata("King Arthur")
# y.setdata(3.14159)


# x.display()
# y.display()

# x.data = 'New value'
# x.display()

# x.anothername = 'spam'
# print(x.anothername)

# class SecondClass(FirstClass):
#     def display(self):
#         print('Current value = "%s"' % self.data)

# z = SecondClass()
# z.setdata(42)
# z.display()

# class ThirdClass(SecondClass):
#     def __init__(self, value):
#         self.data = value
#     def __add__(self, other):
#         return ThirdClass(self.data + other)
#     def __str__(self):
#         return '[ThirdClass: %s]' % self.data
#     def mul(self, other):
#         self.data *= other

# a = ThirdClass('abc')
# a.display()
# print(a)
# b = a + 'xyz'
# b.display()

# print(b)

# a.mul(3)
# print(a)

class rec: pass
rec.name = 'Bob'
rec.age = 40
print(rec.name)


x = rec()
y = rec()

print(x.name, y.name)

x.name = 'Sue'
print(rec.name, x.name, y.name)

print(list(rec.__dict__.keys()))
print(list(name for name in rec.__dict__ if not name.startswith('__')))
print(list(x.__dict__.keys()))
print(list(y.__dict__.keys()))

print(x.name, x.__dict__['name'])
print(x.age)
# print(x.__dict__['age'])

print(x.__class__)
print(rec.__base__)

def uppername(obj):
    return obj.name.upper()

print(uppername(x))

rec.method = uppername
print(x.method())
print(y.method())
print(rec.method(x))

rec = ('Bob', 40.5, ['dev', 'mgr'])
print(rec[0])

rec = {}
rec['name'] = 'Bob'
rec['age'] = 40.5
rec['jobs'] = ['dev', 'mgr']
print(rec['name'])


class rec: pass
rec.name = 'Bob'
rec.age = 40.5
rec.jobs = ['dev', 'mgr']
print(rec.name)

class rec: pass
pers1 = rec()
pers1.name = 'Bob'
pers1.jobs = ['dev', 'mgr']
pers1.age = 40.5

pers2 = rec()
pers2.name = 'Sue'
pers2.jobs = ['dev', 'cto']
print(pers1.name, pers2.name)


class Person:
    def __init__(self, name, jobs, age=None):
        self.name = name
        self.jobs = jobs
        self.age = age
    def info(self):
        return (self.name, self.jobs)

rec1 = Person('Bob', ['dev', 'mgr'], 40.5)
rec2 = Person('Sue', ['dev', 'cto'])

print(rec1.jobs, rec2.info())

