from Models.Base import *
from Models.Rooms import Rooms
class RoomsController:

    @classmethod
    def get(cls):
        return Rooms.select()

    @classmethod
    def show(cls,id):
        return Rooms.get_or_none(id)

    @classmethod
    def add(cls,number,category_id,floor_id,status_id):
        Rooms.create(number=number,
                     category_id=category_id,
                     floor_id=floor_id,
                     status_id=status_id)

    @classmethod
    def delete(cls,id):
        Rooms.delete().where(Rooms.id == id).execute()

    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            Rooms.update({key: value}).where(Rooms.id == id).execute()


if __name__ == "__main__":
    #FloorsController.add('4')
    pass