from flask import Flask
from flask_restx import Api
from app.controllers.user_controller import user_ns
from app.controllers.car_controller import car_ns
from app.controllers.rental_controller import rental_ns
from app.extensions import db, bcrypt
from flask_jwt_extended import JWTManager
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "sudecarrentalplatform")

    api = Api(app, title="API", version="1.0", description="Car Rental Platform API")

    db.init_app(app)
    bcrypt.init_app(app)
    jwt = JWTManager(app)

    api.add_namespace(user_ns, path="/users")
    api.add_namespace(car_ns, path="/cars")
    api.add_namespace(rental_ns, path="/rental")

    with app.app_context():
        db.create_all()

    return app
