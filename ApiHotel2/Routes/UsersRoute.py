from flask import Blueprint, Flask, jsonify, request
from datetime import *
from Controllers.UserController import UserController

users_bp = Blueprint('users', __name__, url_prefix='/users')

@users_bp.route('/', methods=['GET', 'POST'])
def users():
    if request.method == 'POST':
        data = request.get_json()
        if not data or 'login' not in data or 'password' not in data:
            print("Заполните поля login и password")
            return jsonify(
                {
                    "message": "Заполните поля login и password"
                }
            ), 400
        if UserController.show_login(data['login']) is None:
            UserController.add(data['login'], data['password'])
            return jsonify(
                {
                    "message": f"Пользователь {data['login']} создан"
                }
            ), 201
        else:
            print("Пользователь с таким логином существует")
            return jsonify(
                {
                    "message": "Пользователь с таким логином существует"
                }
            ), 409



    # Вывод списка пользователей по маршруту users
    users = UserController.get()  # тип СПИСОК
    # СПИСОК надо преобразовать в СПИСОК словарей
    json_users = []
    for user in users:
        json_users.append(
            {
                "id": user.id,
                "login": user.login,
                "password": user.password,
                "role_id": user.role_id.name
            }
        )
    return jsonify(json_users)

@users_bp.route('/ban/<int:id>')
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

@users_bp.route('/date_auth/<int:id>')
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
