from flask import Blueprint, redirect, url_for, jsonify, request
from Controllers.StatusController import StatusController

status_bp = Blueprint('statuses', __name__, url_prefix='/status')
@status_bp.route('/')
def statuses():
    statuses = StatusController.get()
    json_status = []
    for status in statuses:
        json_status.append(
            {
                'id':status.id,
                'status':status.status

            }
        )
    return jsonify(json_status)

@status_bp.route('/<int:id>')
def status(id):
    status = StatusController.show(id)
    if status:
        return jsonify(
            {
                'id':status.id,
                'status':status.status
            }
        ),200
    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такого статуса не существует'
            }
        ),404

@status_bp.route('/<int:id>',methods=["POST"])
def add():
    data = request.get_json()
    if not data or 'status' in data:
        return jsonify(
            {
                "success": False,
                'message': 'Заполните поля для добавления статуса'
            }
        ),400
    else:
        StatusController.add(status=data['status'])
        return jsonify(
            {
                "success": True,
                'message': 'Статус добавлен'
            }
        ),200

@status_bp.route('/<int:id>',methods=["POST"])
def update(id):
    status = StatusController.show(id)
    if status:
        data = request.get_json()
        if not data:
            return jsonify(
                {
                    "success": False,
                    'message': 'Заполните поля для изменения данных Статуса'
                }
            ), 400
        else:
            for key,value in data.items:
                StatusController.update(status.id, **data)
                return redirect(url_for('statuses.status',id=id))

            return jsonify(
                {
                    "success": True,
                    'message': 'Статус изменён'
                }
            ), 200

    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такого Статуса не существует в системе'
            }
        ),404







