from flask_login import UserMixin
from Models.Base import *


class RoomCategory(UserMixin,Base):
    '''
     class RoomCategory(UserMixin): Класс описывающий категорию Комнаты
        #id = первичный ключ
        #category = описание категории комнаты
    '''

    id = PrimaryKeyField()
    category = CharField(max_length=100)

    class Meta:
        table_name = 'room_category'

if __name__ == "__main__":
    pass