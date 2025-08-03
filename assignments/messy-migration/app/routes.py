from flask import Blueprint, request, jsonify
from app.services import get_all_users, get_user_by_id, create_user, delete_user

user_bp = Blueprint('users', __name__)

@user_bp.route('/users', methods=['GET'])
def list_users():
    users = get_all_users()
    return jsonify([{"id": u.id, "name": u.name, "email": u.email} for u in users])

@user_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = get_user_by_id(user_id)
    if user:
        return jsonify({"id": user.id, "name": user.name, "email": user.email})
    return jsonify({"error": "User not found"}), 404

@user_bp.route('/users', methods=['POST'])
def add_user():
    data = request.json
    if not data.get("name") or not data.get("email"):
        return jsonify({"error": "Name and Email are required"}), 400
    user = create_user(data["name"], data["email"])
    return jsonify({"id": user.id, "name": user.name, "email": user.email}), 201

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
def remove_user(user_id):
    user = delete_user(user_id)
    if user:
        return jsonify({"message": "User deleted"})
    return jsonify({"error": "User not found"}), 404
