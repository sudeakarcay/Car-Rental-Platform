from flask import request
from flask_restx import Namespace, Resource, fields, marshal
from app.services.car_service import (
    add_car,
    update_car,
    delete_car,
    get_cars_by_user_id,
    get_all_cars
)
from app.models.car import Car
from flask_jwt_extended import jwt_required, get_jwt_identity


# I have implemented JWT Token logic for update operations. Users have to signup or login to perform activities.

car_ns = Namespace("cars", description="Car and Rental CRUD Operations")

car_model = car_ns.model("Car", {
    "id": fields.Integer(readOnly=True, description="Car ID"),
    "brand": fields.String(required=True, description="Car brand"),
    "model": fields.String(required=True, description="Car model"),
    "year": fields.Integer(required=True, description="Manufacture year"),
    "price": fields.Float(required=True, description="Car price"),
    "is_available": fields.Boolean(description="Availability of the car"),
    "user_id": fields.Integer(description="User ID")
})


# I created another model for this because I do not want any user to see who rented the car. Only the car owner should see that

rented_car = car_ns.inherit(
    "RentedCar",
    car_model,
    {
        "rented_by": fields.Integer(description="User ID who rented the car"),
    }
)

@car_ns.route("/all-cars")
class CarList(Resource):
    @jwt_required()
    def get(self, id):
        user_id = get_jwt_identity()
        car = Car.query.get(id)
        if not car:
            car_ns.abort(404, "Car not found")

        if car.user_id == user_id:
            return marshal(car, rented_car), 200
        else:
            return marshal(car, car_model), 200

    @jwt_required()
    @car_ns.expect(car_model, validate=True)
    @car_ns.marshal_with(car_model, code=200)
    def post(self):
        data = request.get_json()
        user_id = get_jwt_identity()
        try:
            car = add_car(
                user_id=user_id,
                brand=data["brand"],
                model=data["model"],
                year=data["year"],
                price=data["price"],
                is_available=data.get("is_available", True)
            )
            return car, 200
        except Exception as e:
            car_ns.abort(400, str(e))

@car_ns.route("/car/<int:id>")
class CarItem(Resource):
    @car_ns.marshal_with(car_model)
    def get(self, id):
        car = Car.query.get(id)
        if not car:
            car_ns.abort(404, "Car not found")
        return car, 200

    @jwt_required()
    @car_ns.expect(car_model, validate=True)
    @car_ns.marshal_with(car_model)
    def put(self, id):
      data = request.get_json()
      user_id = get_jwt_identity()
      try:
        car = update_car(id, user_id, data)
        return car, 200
      except Exception as e:
        car_ns.abort(400, str(e))

    @jwt_required()
    def delete(self, id):
        user_id = get_jwt_identity()
        try:
            delete_car(id, user_id)
            return {"message": "Car deleted successfully!"}, 200
        except Exception as e:
            car_ns.abort(400, str(e))

@car_ns.route("/my-cars")
class UserCars(Resource):
    @jwt_required()
    @car_ns.marshal_list_with(car_model)
    def get(self):
        user_id = get_jwt_identity()
        cars = get_cars_by_user_id(user_id)
        return marshal(cars, rented_car), 200
