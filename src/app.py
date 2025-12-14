from flask import Flask, send_from_directory
import os
from .config import Config
from .api.autenticazione_api import auth_bp
from .api.conti_api import conti_bp
from .api.movimenti_api import movimenti_bp, webhook_bp

def create_app():
    app = Flask(__name__, static_folder="../frontend", static_url_path="/")
    app.config["SECRET_KEY"] = Config.SECRET_KEY

    # API REST
    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    app.register_blueprint(conti_bp, url_prefix="/api/v1/conti")
    app.register_blueprint(movimenti_bp, url_prefix="/api/v1/movimenti")
    app.register_blueprint(webhook_bp)  

    # Frontend
    # Serve i file statici dalla cartella frontend 
    FRONTEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../frontend"))

    @app.route("/", defaults={"path": "index.html"})
    @app.route("/<path:path>")
    def serve_frontend(path):

        file_path = os.path.join(FRONTEND_DIR, path)
        if os.path.exists(file_path):
            return send_from_directory(FRONTEND_DIR, path)
        return send_from_directory(FRONTEND_DIR, "index.html")

    return app
