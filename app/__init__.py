from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from config import Config
import pymysql

pymysql.install_as_MySQLdb()

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "warning"

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    from app.routes.auth import auth_bp
    from app.routes.main import main_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()
        seed_categories()

    return app

def seed_categories():
    from app.models import Category
    from sqlalchemy.exc import IntegrityError

    default_categories = [
        "Digital Art",
        "Anime",
        "Portrait",
        "Fan Art",
        "Concept Art",
        "Landscape",
        "Chibi"
    ]

    for name in default_categories:
        exists = Category.query.filter_by(category_name=name).first()
        if not exists:
            try:
                db.session.add(Category(category_name=name))
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
