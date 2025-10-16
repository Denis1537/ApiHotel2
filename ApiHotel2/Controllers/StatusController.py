from Models.Base import *
from Models.Status import Status
class StatusController:

    @classmethod
    def get(cls):
        return Status.select()

    @classmethod
    def show(cls,id):
        return Status.get_or_none(id)

    @classmethod
    def add(cls,status):
        Status.create(status=status)

    @classmethod
    def delete(cls,id):
        Status.delete().where(Status.id == id).execute()

    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            Status.update({key: value}).where(Status.id == id).execute()


if __name__ == "__main__":
    #FloorsController.add('4')
    pass