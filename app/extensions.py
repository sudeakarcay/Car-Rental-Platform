# This file is used to manage all extensions
from flask_sqlalchemy import SQLAlchemy
from flask_restx import Api
from flask_bcrypt import Bcrypt

api = Api()
db = SQLAlchemy()
bcrypt = Bcrypt()
