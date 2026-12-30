class Person: #Начало класса
    def __init__(self, name, job=None, pay=0):     #Конструктор принимает три аргумента
        self.name = name                    #Заполнитьь при  создании
        self.job = job                      #self - новый объект экземпляра
        self.pay = pay
    def lastName(self):
        return self.name.split()[-1]
    def giveRaise(self, percent):
        self.pay = int (self.pay * (1 + percent))
    def __repr__(self):
        return '[Person: %s, %s]' % (self.name, self.pay)


class Manager:
    def __init__(self, name, pay):
        self.person = Person(name, 'mgr', pay)              #я как понимаю этор экземпляр персон 
    def giveRaise(self, percent, bonus=.10):            
        self.person.giveRaise(percent + bonus)
    def __getattr__(self, attr):                        #не понимаю что делает 
        return getattr(self.person, attr)
    def __repr__(self):                                 #по сути когда пытаеются чет вытащить из экзмпляра менджер то он возвращает данные из экземпляра персон, у котрого тоже есть встроеная операция возвразения и он вернет то что сам обно возвращает 
        return str(self.person)

if __name__ == '__main__':
    #код самттестирования
    bob = Person('Bob Smith')                   #Тестирование класса
    sue = Person('Sue Jones', job='dev', pay=100000)   #Автоматически
    
    print(bob)
    print(sue)
    print(bob.lastName(), sue.lastName())
    sue.giveRaise(.10)
    print(sue)

    tom = Manager('Tom Jones', 100000)
    tom.giveRaise(.10)
    
    print(tom.lastName())
    print(tom)

    print('--All three--')
    for obj in (bob, sue, tom):
        obj.giveRaise(.10)
        print(obj)


