from flask_login import UserMixin
from Models.Base import *
from Models import RoomCategory,Floors
from Models.Status import Status


class Rooms(UserMixin,Base):
    '''
     class Rooms(UserMixin): Класс описывающий Комнаты
        #id = первичный ключ
        #number = номер комнаты
        #category_id = Связь с моделью floor
        #floor_id = Связь с моделью floor
        #status_id = Связь с моделью floor
    '''

    id = PrimaryKeyField()
    number = CharField(max_length=5)
    category_id = ForeignKeyField(RoomCategory)
    floor_id = ForeignKeyField(Floors)
    status_id = ForeignKeyField(Status, null=True)

    class Meta:
        table_name = 'rooms'

if __name__ == "__main__":
    pass