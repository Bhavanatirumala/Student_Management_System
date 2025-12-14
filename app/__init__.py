import os
from dotenv import load_dotenv
from flask import Flask
from flask_wtf import CSRFProtect

from .models import db, login_manager
csrf = CSRFProtect()


def create_app() -> Flask:
    load_dotenv()

    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", "sqlite:///sms.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["PER_PAGE"] = int(os.getenv("PER_PAGE", 10))

    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "main.login"
    login_manager.login_message_category = "warning"

    with app.app_context():
        db.create_all()

    from .routes import main_bp

    app.register_blueprint(main_bp)

    return app

