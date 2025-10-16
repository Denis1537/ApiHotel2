from Models.User import Users
from datetime import datetime
class UserController:

    @classmethod
    def get(cls):
        return Users.select()

    @classmethod
    def show_login(cls,login):
        return Users.get_or_none(Users.login == login)

    @classmethod
    def show(cls,id):
        return Users.get_or_none(id)

    @classmethod
    def add(cls,login,password,role_id = 2 ):
        Users.create(login=login,
                     password = password,
                     role_id=role_id)

    @classmethod
    def delete(cls,id):
        Users.delete().where(Users.id == id).execute()

    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            Users.update({key: value}).where(Users.id == id).execute()

    @classmethod
    def auth(cls,login,password):
        user = UserController.show_login(login)
        if user is not None:
            if user.password == password:
                cls.update(user.id, date_auth=datetime.now())
                return user
            else:
                return False
        else:
            return False


if __name__ == "__main__":
    #print(UserController.show_login('user'))
    #UserController.add('qwerr','111111' )
    #print(UserController.show_login('user'))
    #UserController.delete('5')
    #UserController.update(7,login = "qweqwe",password = 12323)
    print(UserController.auth('qweqwe','12323'))