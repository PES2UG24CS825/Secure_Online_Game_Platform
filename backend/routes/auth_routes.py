from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
from werkzeug.security import generate_password_hash, check_password_hash
import random
import smtplib
from email.mime.text import MIMEText

try:
    from backend.database.db import users_collection
except ModuleNotFoundError:
    from database.db import users_collection

auth_bp = Blueprint("auth", __name__, url_prefix='/api/auth')

otp_store = {}

# ================= EMAIL FUNCTION =================
def send_otp_email(receiver_email, otp):
    sender_email = "your_email@gmail.com"      # 🔥 replace
    app_password = "your_app_password"         # 🔥 replace

    msg = MIMEText(f"Your OTP is: {otp}")
    msg['Subject'] = "Secure FPS OTP"
    msg['From'] = sender_email
    msg['To'] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()
        print(f"OTP sent to {receiver_email}")
    except Exception as e:
        print("Email Error:", e)

# ================= SIGNUP =================
@auth_bp.route('/signup', methods=['POST'])
@cross_origin()
def signup():
    data = request.get_json()

    email = data.get('email').strip().lower()
    password = data.get('password')
    username = data.get('username', email.split('@')[0])

    if users_collection.find_one({'email': email}):
        return jsonify({'success': False, 'message': 'User exists'}), 409

    users_collection.insert_one({
        'email': email,
        'username': username,
        'password': generate_password_hash(password)
    })

    return jsonify({'success': True, 'message': 'Signup successful'}), 201

# ================= LOGIN =================
@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()

        email = data.get("email").strip().lower()
        password = data.get("password")

        user = users_collection.find_one({'email': email})

        if not user:
            return jsonify({"message": "User not found"}), 404

        if not check_password_hash(user.get("password"), password):
            return jsonify({"message": "Invalid password"}), 401

        otp = str(random.randint(100000, 999999))
        otp_store[email] = otp

        print("OTP:", otp)
        send_otp_email(email, otp)

        return jsonify({
            "mfa_required": True,
            "email": email
        }), 200

    except Exception as e:
        print("LOGIN ERROR:", str(e))
        return jsonify({"message": "Server error"}), 500

# ================= VERIFY OTP =================
@auth_bp.route('/verify-otp', methods=['POST'])
def verify_otp():
    try:
        data = request.get_json()

        email = data.get("email")
        otp = data.get("otp")

        if otp_store.get(email) == otp:
            return jsonify({"status": "success"}), 200
        else:
            return jsonify({"message": "Invalid OTP"}), 401

    except Exception as e:
        print("OTP ERROR:", str(e))
        return jsonify({"message": "Server error"}), 500
    
# @auth_bp.route('/profile', methods=['GET'])
# @cross_origin()
# def profile():
#     email = request.args.get('email')
#     if not email:
#         return jsonify({'success': False, 'message': 'Email query param required'}), 400

#     user = users_collection.find_one({'email': email.strip().lower()}, {'password': 0})
#     if not user:
#         return jsonify({'success': False, 'message': 'Not found'}), 404

#     user['_id'] = str(user['_id'])
#     return jsonify({'success': True, 'user': user}), 200
