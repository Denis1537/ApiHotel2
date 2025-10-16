from Models.Base import *
from Models.RoomCategory import RoomCategory
class RoomCategoryController:

    @classmethod
    def get(cls):
        return RoomCategory.select()

    @classmethod
    def show(cls,id):
        return RoomCategory.get_or_none(id)

    @classmethod
    def add(cls,category):
        RoomCategory.create(category=category)

    @classmethod
    def delete(cls,id):
        RoomCategory.delete().where(RoomCategory.id == id).execute()

    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            RoomCategory.update({key: value}).where(RoomCategory.id == id).execute()


if __name__ == "__main__":
    #FloorsController.add('4')
    pass