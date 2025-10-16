from flask import Blueprint, redirect, url_for, jsonify, request
from Controllers.RoomsController import RoomsController

room_bp = Blueprint('room', __name__, url_prefix='/room')
@room_bp.route('/')
def rooms():
    rooms = RoomsController.get()
    json_room = []
    for room in rooms:
        json_room.append(
            {
                'id':room.id,
                'number':room.category,
                'category_id':room.category_id,
                'floor_id': room.floor_id,
                'status_id': room.status_id

            }
        )
    return jsonify(json_room)

@room_bp.route('/<int:id>')
def room(id):
    room = RoomsController.show(id)
    if room:
        return jsonify(
            {
                'id':room.id,
                'number':room.category,
                'category_id':room.category_id,
                'floor_id': room.floor_id,
                'status_id': room.status_id
            }
        ),200
    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такой комнаты не существует'
            }
        ),404

@room_bp.route('/<int:id>',methods=["POST"])
def add():
    data = request.get_json()
    if not data or 'number' not in data or 'category_id' not in data or 'floor_id' not in data or 'status_id' not in data:
        return jsonify(
            {
                "success": False,
                'message': 'Заполните поля для добавления комнаты'
            }
        ),400
    else:
        RoomsController.add(number=data['number'],category_id=data['category_id'],floor_id=data['floor_id'],status_id=data['status_id'])
        return jsonify(
            {
                "success": True,
                'message': 'Комната добавлена'
            }
        ),200

@room_bp.route('/<int:id>',methods=["POST"])
def update(id):
    room = RoomsController.show(id)
    if room:
        data = request.get_json()
        if not data:
            return jsonify(
                {
                    "success": False,
                    'message': 'Заполните поля для изменения данных о комнате'
                }
            ), 400
        else:
            for key,value in data.items:
                RoomsController.update(room.id, **data)
                return redirect(url_for('rooms.rooms',id=id))

            return jsonify(
                {
                    "success": True,
                    'message': 'Комната изменена'
                }
            ), 200

    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такой комнаты не существует в системе'
            }
        ),404







