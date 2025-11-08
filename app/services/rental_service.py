from app.models.car import Car
from app.models.user import User
from app.extensions import db

def rent_car(user_id, car_id):
    user = User.query.get(user_id)
    car = Car.query.get(car_id)

    if not user:
        raise ValueError("User not found")
    if not car:
        raise ValueError("Car not found")
    if car.user_id == user_id:
        raise PermissionError("You cannot rent your own car")
    if not car.is_available:
        raise ValueError("Car is already rented")

    existing_rental = Car.query.filter_by(rented_by=user_id).first()
    if existing_rental:
        raise ValueError("You can only rent one car at a time")

    car.is_available = False
    car.rented_by = user_id
    db.session.commit()
    return car


def return_car(user_id, car_id):
    car = Car.query.get(car_id)
    if not car:
        raise ValueError("Car not found")

    if car.rented_by != user_id:
        raise PermissionError("You can only return your own rented car")

    car.is_available = True
    car.rented_by = None
    db.session.commit()
    return car


def get_user_rented_car(user_id):
    return Car.query.filter_by(rented_by=user_id).first()
