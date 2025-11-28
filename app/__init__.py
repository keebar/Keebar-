from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from app import models

    from app.routes import main
    app.register_blueprint(main.bp)

    from app.routes import customers
    app.register_blueprint(customers.bp)

    from app.routes import price_requests
    app.register_blueprint(price_requests.bp)

    return app
