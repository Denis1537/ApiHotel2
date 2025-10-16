from datetime import datetime
from flask import Flask, jsonify, request
import locale  # включить локализацию

from Controllers.UserController import UserController
from Middleware.Auth import JWTManager
from Routes.UsersRoute import users_bp
from Routes.ClientsRoute import client_bp
from Routes.FloorsRoute import floor_bp
from Routes.RoomCategoryRoute import room_category_bp
from Routes.StatusRoute import status_bp
from Routes.RoomsRoute import room_bp
locale.setlocale(locale.LC_ALL, 'ru_RU')
application = Flask(__name__)
SECRET_KEY = 'la-la-la-lalala'
jwt_manager = JWTManager(SECRET_KEY)
#Регистрируем маршруты
application.register_blueprint(users_bp)
application.register_blueprint(client_bp)
application.register_blueprint(floor_bp)
application.register_blueprint(room_category_bp)
application.register_blueprint(status_bp)
application.register_blueprint(room_bp)


@application.route('/', methods=['POST'])
def login():
    ''' Отправить  login,password, с помощью метода auth() проверить и выдать токен
    Args:
        login:
        password:
    Returns:
        json
    '''
    data = request.get_json()  # Данные от API при вводе данных
    user = UserController.auth(data['login'], data['password'])

    if user:
        # создать токен
        token = jwt_manager.create_token(user.id, user.login, user.role_id.id)

        return jsonify({
            'success': True,
            'token': token,
            'id': int(user.id),
            'login': str(user.login),
            'role_id': int(user.role_id.id),
        }), 200
    else:
        return jsonify({
            'success': False,
            'error': 'Неверный логин или пароль'
        }), 401



@application.route('/user/<int:id>',methods = ['GET','POST'])
def user(id):
    user = UserController.show(id)
    if user is None:
        return jsonify(
            {
                "message": f"Такого пользователя не существует в БД."
            }
        )
    if request.method == 'POST':
        data = request.get_json() # Список ключ:значения из запроса json
        if not data:
            return jsonify(
                {
                    "message": f"Введите данные для редактирования пользователя {user.login}"
                }
            )
        if UserController.show_login(data['login']) is not None:
            return jsonify(
                {
                    "message": f"Пользователь c логином {data['login']} уже существует в БД."
                }
            )

        if data['login'] != '':
            UserController.update(id,login=data['login'])
            return jsonify(
                {
                    "message": f"Логин пользователя изменен"
                }
            ),200



        return jsonify(
            {
                "message": f"Будем редактировать пользователя {user}"
            }
        )
    return jsonify(
        {
            "id" : user.id,
            "login" : user.login,
            "password" : user.password,
            "role_id" : user.role_id.name,
            "ban" : user.ban,
            "date_auth" : user.date_auth,
            "first_auth" : user.first_auth,
        }
    )

@application.route('/ban/<int:id>')
def ban(id):
    user = UserController.show(id)
    if user is None:
        return jsonify(
            {
                "message": f"Такого пользователя не существует в бд"
            }
        ),404
    UserController.update(id, ban = not user.ban)

    return jsonify(
        {
            "message": f"Статус блокировки пользователя изменен на {not user.ban}"
        }
    ), 201

@application.route('/date_auth/<int:id>')
def date_auth(id):
    user = UserController.show(id)
    if user is None:
        return jsonify(
            {
                "message": f"Такого пользователя не существует в бд"
            }
        ), 404
    UserController.update(id, date_auth = datetime.now().date())
    return jsonify(
        {
            "message": f"Дата авторизации пользователя изменен на {datetime.now().date()}"
        }
    ),201

if __name__ == "__main__":
    application.run(debug=True, port=5003)

