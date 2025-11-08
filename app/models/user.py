from app.extensions import db
import enum

# I did not know how to create a model with FLask so I used this website to learn it=> https://rest-apis-flask.teclado.com/docs/flask_jwt_extended/user_model_and_schema/, then I added the additional columns and enum usage.

class UserRole(enum.Enum):
    USER = "user"
    MERCHANT = "merchant"


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False) # Table should be unique based on username
    password = db.Column(db.String(80), nullable=False)
    role = db.Column(db.Enum(UserRole), nullable=False) # Since there are 2 user types, I defined role as enum type instead defining it as varchar because I think its the best practice

    cars_owned = db.relationship(
        "Car",
        foreign_keys="Car.user_id",
        back_populates="owner"
    )

    cars_rented = db.relationship(
        "Car",
        foreign_keys="Car.rented_by",
        back_populates="renter"
    )
