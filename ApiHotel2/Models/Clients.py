from flask_login import UserMixin
from Models.Base import *


class Clients(UserMixin,Base):
    '''
     class Clients(UserMixin): Класс описывающий Клиента
        #id = первичный ключ
        #fullname = ФИО
        #email = электронная почта
        #phone = номер телефона
    '''

    id = PrimaryKeyField()
    fullname = CharField(max_length=255)
    email = CharField(max_length=100,null=True)
    phone = CharField(max_length=12,null=True)

    class Meta:
        table_name = 'clients'

if __name__ == "__main__":
    pass