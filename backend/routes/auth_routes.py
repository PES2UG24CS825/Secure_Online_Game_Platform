
from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
from werkzeug.security import generate_password_hash, check_password_hash

try:
    from backend.database.db import users_collection
except ModuleNotFoundError:
    from database.db import users_collection

auth_bp = Blueprint("auth", __name__, url_prefix='/api/auth')


@auth_bp.route('/signup', methods=['POST'])
@cross_origin()
def signup():
    data = request.get_json(force=True)
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'success': False, 'message': 'Email and password required'}), 400

    email = data['email'].strip().lower()
    username = data.get('username', email.split('@')[0]).strip()
    existing = users_collection.find_one({'email': email})
    if existing:
        return jsonify({'success': False, 'message': 'User already exists'}), 409

    hashed_password = generate_password_hash(data['password'])
    user_doc = {
        'email': email,
        'username': username,
        'password': hashed_password,
        'created_at': request.environ.get('REQUEST_TIME')
    }
    users_collection.insert_one(user_doc)
    return jsonify({'success': True, 'message': 'Account created successfully'}), 201


@auth_bp.route('/login', methods=['POST'])
@cross_origin()
def login():
    data = request.get_json(force=True)
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'success': False, 'message': 'Email and password required'}), 400

    email = data['email'].strip().lower()
    user = users_collection.find_one({'email': email})
    if not user or not check_password_hash(user['password'], data['password']):
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

    return jsonify({'success': True, 'message': 'Login successful', 'user': {
        'email': user['email'],
        'username': user['username']
    }}), 200


@auth_bp.route('/profile', methods=['GET'])
@cross_origin()
def profile():
    email = request.args.get('email')
    if not email:
        return jsonify({'success': False, 'message': 'Email query param required'}), 400

    user = users_collection.find_one({'email': email.strip().lower()}, {'password': 0})
    if not user:
        return jsonify({'success': False, 'message': 'Not found'}), 404

    user['_id'] = str(user['_id'])
    return jsonify({'success': True, 'user': user}), 200
