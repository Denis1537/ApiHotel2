from flask_login import UserMixin
from Models.Base import *


class Floors(UserMixin,Base):
    '''
     class Clients(UserMixin): Класс описывающий Клиента
        #id = первичный ключ
        #floor = этаж
    '''

    id = PrimaryKeyField()
    floor = CharField(max_length=3)

    class Meta:
        table_name = 'floors'

if __name__ == "__main__":
    pass