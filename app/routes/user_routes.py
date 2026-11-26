
from flask import Blueprint
from app.controllers.user_controller import UserController

user_bp = Blueprint("user", __name__)

user_bp.route(
    "/users",
    methods=["POST"]
)(UserController.create_user)
