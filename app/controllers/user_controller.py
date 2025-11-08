from flask import request
from flask_restx import Namespace, Resource, fields
from app.services.user_service import signup, verify_password
from app.models.user import User, UserRole
from flask_jwt_extended import create_access_token

user_ns = Namespace("users", description="User CRUD operations")

user_signup_model = user_ns.model(
    "UserSignup",
    {
        "username": fields.String(required=True, description="Username"),
        "password": fields.String(required=True, description="User password"),
        "role": fields.String(
            required=True,
            description="User role (user or merchant)",
            enum=[role.value for role in UserRole],
        ),
    },
)

user_login_model = user_ns.model(
    "UserLogin",
    {
        "username": fields.String(required=True, description="Username"),
        "password": fields.String(required=True, description="User password")
    },
)

user_response_model = user_ns.model(
    "UserResponse",
    {
        "id": fields.Integer(description="User ID"),
        "username": fields.String(description="Username"),
        "role": fields.String(description="User role"),
    },
)


@user_ns.route("/signup")
class Signup(Resource):
    @user_ns.expect(user_signup_model, validate=True)
    @user_ns.marshal_with(user_response_model, code=200)
    def post(self):
        data = request.get_json()
        username = data.get("username")
        password = data.get("password")
        role = data.get("role")
        if role not in [r.value for r in UserRole]:
            user_ns.abort(400, "Invalid role!")
        try:
            user = signup(username, password, role)
            return user, 200
        except Exception as e:
            user_ns.abort(400, f"Error while creating user: {str(e)}")


@user_ns.route("/login")
class Login(Resource):
    @user_ns.expect(user_login_model, validate=True)
    def post(self):
        data = request.get_json()
        username = data.get("username")
        password = data.get("password")
        user = User.query.filter_by(username=username).first()
        if not user:
            return {"message": "User not found"}, 404

        if not verify_password(user, password):
            return {"message": "Invalid password"}, 401

        access_token = create_access_token(identity=str(user.id))
        return {"access_token": access_token, "role": user.role.value}, 200
