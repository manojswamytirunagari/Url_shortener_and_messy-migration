from flask import Flask
from app.routes import user_bp
from app.database import init_db

def create_app():
    app = Flask(__name__)
    app.register_blueprint(user_bp)
    init_db()
    return app
