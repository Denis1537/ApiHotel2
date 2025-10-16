from Models.Base import *
from Models.Roles import Roles
from flask_login import UserMixin


class Users(UserMixin,Base):
    '''
     class Users(UserMixin, Base): Класс описывающий пользователя
        #id = первичный ключ
        #login = логин поьзователя с уникальным именем и кол-вом символов менее 50
        password = Пароль к учётной записи
        role_id = связь с Моделью Роли
        ban = заблокированные пользователи
        date_auth = Дата входа
        first_auth = событие при первой авторизации
    '''

    id = PrimaryKeyField()
    login = CharField(unique=True, max_length=50)
    password = CharField()
    role_id = ForeignKeyField(Roles, backref='users')
    ban = BooleanField(default=False)
    date_auth = DateField(default=None)
    first_auth = CharField()


    class Meta:
        table_name = 'users'

if __name__ == "__main__":
    pass