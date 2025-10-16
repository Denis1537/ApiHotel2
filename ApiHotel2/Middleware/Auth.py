import datetime

import jwt
import datetime as dt
from flask import Flask

class JWTManager:
    def __init__(self, secret_key, algorithm = 'HS256'):
        self.secret_key = secret_key
        self.algorithm = algorithm

    def create_token(self,id,login,role_id):
        '''
        Метод создания токена
        Args
         id: ИД пользователя
         login: Логин пользователя
         role_id: ИД Роли пользователя
         'exp' : срок хранения токена - 24 часа
        Returns:
             Токен
        '''
        payload = {
            'id':id,
            'login': login,
            'role_id': role_id,
            'exp':datetime.datetime.now() + datetime.timedelta(hours=24)
        }
        return jwt.encode(payload, self.secret_key,algorithm=self.algorithm)

    def verify_token(self,token):
        '''
        Args
            token: полученый токен
        Return:
            Вернёт данные токена
        '''
        try:
            payload = jwt.decode(token,self.secret_key,algorithms=[self.algorithm])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None

if __name__ == '__main__':
    token = JWTManager('qweqwe')
    token1 = (token.create_token(1,'qweqwe','1'))
    print(token1)
    print(token.verify_token(token1 ))