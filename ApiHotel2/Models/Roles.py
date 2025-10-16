from Models.Base import *

class Roles(Base):
    '''
    Клас описывающая таблицу Ролей пользователя
    id = Первичный ключ
    name = название с уникальным именем и кол-вом символов менее 100
    '''

    id = PrimaryKeyField()
    name = CharField()
    class Meta:
        table_name = 'roles'

if __name__ == "__main__":
    pass