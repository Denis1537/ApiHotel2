from flask import Blueprint, redirect, url_for, jsonify, request
from Controllers.FloorsController import FloorsController

floor_bp = Blueprint('floors', __name__, url_prefix='/floors')
@floor_bp.route('/')
def floors():
    floors = FloorsController.get()
    json_floor = []
    for floor in floors:
        json_floor.append(
            {
                'id':floor.id,
                'floor':floor.floor

            }
        )
    return jsonify(json_floor)

@floor_bp.route('/<int:id>')
def floor(id):
    floor = FloorsController.show(id)
    if floor:
        return jsonify(
            {
                'id':floor.id,
                'floor':floor.floor
            }
        ),200
    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такого этажа не существует'
            }
        ),404

@floor_bp.route('/<int:id>',methods=["POST"])
def add():
    data = request.get_json()
    if not data or 'floor' in data:
        return jsonify(
            {
                "success": False,
                'message': 'Заполните поля для добавления этажа'
            }
        ),400
    else:
        FloorsController.add(floor=data['floor'])
        return jsonify(
            {
                "success": True,
                'message': 'Этаж добавлен'
            }
        ),200

@floor_bp.route('/<int:id>',methods=["POST"])
def update(id):
    floor = FloorsController.show(id)
    if floor:
        data = request.get_json()
        if not data:
            return jsonify(
                {
                    "success": False,
                    'message': 'Заполните поля для изменения данных этажа'
                }
            ), 400
        else:
            for key,value in data.items:
                FloorsController.update(floor.id, **data)
                return redirect(url_for('floors.floor',id=id))

            return jsonify(
                {
                    "success": True,
                    'message': 'Этаж изменён'
                }
            ), 200

    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такого этажа не существует в системе'
            }
        ),404







