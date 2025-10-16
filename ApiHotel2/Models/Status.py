from flask_login import UserMixin
from Models.Base import *


class Status(UserMixin,Base):
    '''
     class Statuses(UserMixin): Класс описывающий Статус занятости комнаты
        #id = первичный ключ
        #status = статус занятости
    '''

    id = PrimaryKeyField()
    status = CharField(max_length=255)

    class Meta:
        table_name = 'statuses'

if __name__ == "__main__":
    pass