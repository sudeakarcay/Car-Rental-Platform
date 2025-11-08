from flask import request
from flask_restx import Namespace, Resource, fields
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.rental_service import rent_car, return_car, get_user_rented_car

rental_ns = Namespace("rental", description="Car rental operations")

rented_car_model = rental_ns.model("RentedCar", {
    "id": fields.Integer(description="Car ID"),
    "brand": fields.String(description="Car brand"),
    "model": fields.String(description="Car model"),
    "year": fields.Integer(description="Year"),
    "price": fields.Float(description="Price"),
    "is_available": fields.Boolean(description="Availability"),
    "rented_by": fields.Integer(description="User who rented this car")
})

@rental_ns.route("/rent/<int:car_id>")
class RentCar(Resource):
    @jwt_required()
    @rental_ns.marshal_with(rented_car_model)
    def post(self, car_id):
        user_id = get_jwt_identity()
        try:
            car = rent_car(user_id, car_id)
            return car, 200
        except Exception as e:
            rental_ns.abort(400, str(e))


@rental_ns.route("/return/<int:car_id>")
class ReturnCar(Resource):
    @jwt_required()
    @rental_ns.marshal_with(rented_car_model)
    def post(self, car_id):
        user_id = get_jwt_identity()
        try:
            car = return_car(user_id, car_id)
            return car, 200
        except Exception as e:
            rental_ns.abort(400, str(e))


@rental_ns.route("/my-rented-car")
class MyRentedCar(Resource):
    @jwt_required()
    @rental_ns.marshal_with(rented_car_model)
    def get(self):
        user_id = get_jwt_identity()
        car = get_user_rented_car(user_id)
        if not car:
            rental_ns.abort(404, "You haven't rented any car yet.")
        return car, 200
