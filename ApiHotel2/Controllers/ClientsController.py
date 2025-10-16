from Models.Base import *
from Models.Clients import Clients
class ClientsController:

    @classmethod
    def get(cls):
        return Clients.select()

    @classmethod
    def show(cls,id):
        return Clients.get_or_none(id)

    @classmethod
    def add(cls,fullname,email,phone):
        Clients.create(fullname=fullname,
                     email = email,
                     phone=phone)

    @classmethod
    def delete(cls,id):
        Clients.delete().where(Clients.id == id).execute()

    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            Clients.update({key: value}).where(Clients.id == id).execute()


if __name__ == "__main__":
    #ClientsController.add('Гевкан Сергей Вячеславович','sergeygevkan352006@gmail.com','+79519857669')
    pass