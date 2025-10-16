from Models.Base import *
from Models.Floors import Floors
class FloorsController:

    @classmethod
    def get(cls):
        return Floors.select()

    @classmethod
    def show(cls,id):
        return Floors.get_or_none(id)

    @classmethod
    def add(cls,floor):
        Floors.create(floor=floor)

    @classmethod
    def delete(cls,id):
        Floors.delete().where(Floors.id == id).execute()

    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            Floors.update({key: value}).where(Floors.id == id).execute()


if __name__ == "__main__":
    #FloorsController.add('4')
    pass