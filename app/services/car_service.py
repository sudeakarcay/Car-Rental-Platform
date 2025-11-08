from app.models.car import Car
from app.models.user import User, UserRole
from app.extensions import db

def add_car(user_id, brand, model, year, price, is_available=True):
    user = User.query.get(user_id)
    if not user:
        raise ValueError("Merchant not found")

    if user.role != UserRole.MERCHANT:
        raise PermissionError("Only merchants can add cars")

    car = Car(
        brand=brand,
        model=model,
        year=year,
        price=price,
        is_available=is_available,
        user_id=user.id,
    )

    db.session.add(car)
    db.session.commit()

    return car

def update_car(id, user_id, updated_fields):
    car = Car.query.get(id)
    if not car:
        raise ValueError("Car not found!")

    if int(car.user_id) != int(user_id):
        raise PermissionError("You can only update your own cars!")

    for field in ["brand", "model", "year", "price", "is_available"]:
        if field in updated_fields:
            setattr(car, field, updated_fields[field])

    db.session.commit()
    return car


def delete_car(id, user_id):
    car = Car.query.get(id)
    if not car:
        raise ValueError("Car not found!")

    if int(car.user_id) != int(user_id):
        raise PermissionError("You can only delete your own car!")

    db.session.delete(car)
    db.session.commit()
    return True


def get_cars_by_user_id(user_id):
    return Car.query.filter_by(user_id=user_id).all()

def get_all_cars():
    return Car.query.all()
