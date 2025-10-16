from flask import Blueprint, redirect, url_for, jsonify, request

from Controllers.ClientsController import ClientsController

client_bp = Blueprint('clients', __name__, url_prefix='/clients')
@client_bp.route('/')
def clients():
    clients = ClientsController.get()
    json_client = []
    for client in clients:
        json_client.append(
            {
                'id':client.id,
                'fullname':client.fullname,
                'email':client.email,
                'phone':client.phone,

            }
        )
    return jsonify(json_client)

@client_bp.route('/<int:id>')
def client(id):
    client = ClientsController.show(id)
    if client:
        return jsonify(
            {
                'id': client.id,
                'fullname': client.fullname,
                'email': client.email,
                'phone': client.phone,
            }
        ),200
    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такого клиента не существует в системе'
            }
        ),404

@client_bp.route('/<int:id>',methods=["POST"])
def add():
    data = request.get_json()
    if not data or 'fullname' not in data or 'email' not in data or 'phone' not in data:
        return jsonify(
            {
                "success": False,
                'message': 'Заполните поля для создания клиента'
            }
        ),400
    else:
        ClientsController.add(fullname=data['fullname'],email=data['email'],phone=data['phone'])
        return jsonify(
            {
                "success": True,
                'message': 'Клиент создан'
            }
        ),200

@client_bp.route('/<int:id>',methods=["POST"])
def update(id):
    client = ClientsController.show(id)
    if client:
        data = request.get_json()
        if not data:
            return jsonify(
                {
                    "success": False,
                    'message': 'Заполните поля для изменения данных клиента'
                }
            ), 400
        else:
            for key,value in data.items:
                ClientsController.update(client.id, **data)
                return redirect(url_for('clients.client', id=id))

            return jsonify(
                {
                    "success": True,
                    'message': 'Клиент изменён'
                }
            ), 200

    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такого клиента не существует в системе'
            }
        ),404







