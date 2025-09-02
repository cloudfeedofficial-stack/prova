from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your_secret_key'  # Change this!
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///instance/users.db'

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    from . import routes
    app.register_blueprint(routes.bp)

    from . import models

    with app.app_context():
        db.create_all()

    return app
