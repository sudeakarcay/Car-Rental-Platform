from app.extensions import db
from app.models.user import User

# Reference for table relations: https://www.youtube.com/watch?v=Qf0wri9MvMY

class Car(db.Model):
    __tablename__ = "cars"

    id = db.Column(db.Integer, primary_key=True)
    brand = db.Column(db.String(80), unique=False, nullable=False)
    model = db.Column(db.String(80), unique=False, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    is_available = db.Column(db.Boolean, default=True, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    rented_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    owner = db.relationship(
        "User",
        foreign_keys=[user_id],
        back_populates="cars_owned"
    )

    renter = db.relationship(
        "User",
        foreign_keys=[rented_by],
        back_populates="cars_rented"
    )
