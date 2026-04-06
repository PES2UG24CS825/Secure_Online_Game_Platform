import os
import sys
from flask import Flask
from flask_cors import CORS

# Fix path
backend_dir = os.path.dirname(os.path.abspath(__file__))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

# Auth route
try:
    from backend.routes.auth_routes import auth_bp
except ModuleNotFoundError:
    from routes.auth_routes import auth_bp

def create_app():
    app = Flask(__name__)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    app.register_blueprint(auth_bp)

    @app.route('/health', methods=['GET'])
    def health():
        return {'status': 'ok', 'message': 'Secure FPS backend running'}, 200

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)