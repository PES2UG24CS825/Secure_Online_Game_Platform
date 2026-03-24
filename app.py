import os
import sys
from flask import Flask
from flask_cors import CORS
from routes.visualization_routes import viz_bp

# Ensure backend module imports work when running from backend folder or project root
backend_dir = os.path.dirname(os.path.abspath(__file__))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

try:
    from backend.routes.auth_routes import auth_bp
except ModuleNotFoundError:
    from routes.auth_routes import auth_bp

try:
    from backend.routes.visualization_routes import viz_bp
except ModuleNotFoundError:
    from routes.visualization_routes import viz_bp

def create_app():
    app = Flask(__name__)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    app.register_blueprint(auth_bp)
    app.register_blueprint(viz_bp)

    @app.route('/health', methods=['GET'])
    def health():
        return {'status': 'ok', 'message': 'Secure FPS backend running'}, 200

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
