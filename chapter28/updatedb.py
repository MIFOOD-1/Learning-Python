#ФФайл updatedb.py обновление объекта Person  в базе данных
import shelve
db = shelve.open('persondb')        #Заново отрктыь хранилище shelve
                                    # с тем же самым именем файла

for key in sorted(db):
    print(key, '\t=>', db[key])

sue = db['Sue Jones']
sue.giveRaise(.10)
db['Sue Jones'] = sue

db.close()