from flask import Blueprint, redirect, url_for, jsonify, request
from Controllers.RoomCategoryController import RoomCategoryController

room_category_bp = Blueprint('room_category', __name__, url_prefix='/room_category')
@room_category_bp.route('/')
def room_categorys():
    room_categorys = RoomCategoryController.get()
    json_room_category = []
    for room_category in room_categorys:
        json_room_category.append(
            {
                'id':room_category.id,
                'category':room_category.category

            }
        )
    return jsonify(json_room_category)

@room_category_bp.route('/<int:id>')
def room_category(id):
    room_category = RoomCategoryController.show(id)
    if room_category:
        return jsonify(
            {
                'id':room_category.id,
                'category':room_category.category
            }
        ),200
    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такой категории не существует'
            }
        ),404

@room_category_bp.route('/<int:id>',methods=["POST"])
def add():
    data = request.get_json()
    if not data or 'category' in data:
        return jsonify(
            {
                "success": False,
                'message': 'Заполните поля для добавления категории'
            }
        ),400
    else:
        RoomCategoryController.add(category=data['category'])
        return jsonify(
            {
                "success": True,
                'message': 'Категория добавлена'
            }
        ),200

@room_category_bp.route('/<int:id>',methods=["POST"])
def update(id):
    room_category = RoomCategoryController.show(id)
    if room_category:
        data = request.get_json()
        if not data:
            return jsonify(
                {
                    "success": False,
                    'message': 'Заполните поля для изменения данных категории'
                }
            ), 400
        else:
            for key,value in data.items:
                RoomCategoryController.update(room_category.id, **data)
                return redirect(url_for('room_categorys.room_category',id=id))

            return jsonify(
                {
                    "success": True,
                    'message': 'Категория изменена'
                }
            ), 200

    else:
        return jsonify(
            {
                'success': False,
                'message': 'Такой категории не существует в системе'
            }
        ),404







