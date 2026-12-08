from http import HTTPStatus

from flask import Blueprint, Response, request

from backend.controllers.ResponseEntity import ResponseEntity
from backend.dto.request.CreditBalanceRequest import CreditBalanceRequest
from backend.dto.request.LoginRequest import LoginRequest
from backend.dto.request.RegisterRequest import RegisterRequest
from backend.security.Authentication import authenticated
from backend.services.UserService import UserService


class UserController:

    def __init__(self, user_service: UserService):
        self._user_service = user_service
        self.blueprint = Blueprint("users", __name__, url_prefix="/users")
        self._register_routes()

    def _register_routes(self) -> None:
        self.blueprint.add_url_rule("/register", view_func=self.register, methods=["POST"])
        self.blueprint.add_url_rule("/login", view_func=self.login, methods=["POST"])
        self.blueprint.add_url_rule("/balance", view_func=self.get_balance, methods=["GET"])
        self.blueprint.add_url_rule("/balance/credit", view_func=self.credit_balance, methods=["POST"])

    def register(self) -> Response:
        dto = RegisterRequest.from_json(request.get_data())
        return ResponseEntity.ok(self._user_service.register(dto), HTTPStatus.CREATED)

    def login(self) -> Response:
        dto = LoginRequest.from_json(request.get_data())
        return ResponseEntity.ok(self._user_service.login(dto))

    @authenticated
    def get_balance(self, user_id: int) -> Response:
        return ResponseEntity.ok(self._user_service.get_balance(user_id))

    @authenticated
    def credit_balance(self, user_id: int) -> Response:
        dto = CreditBalanceRequest.from_json(request.get_data())
        return ResponseEntity.ok(self._user_service.credit_balance(user_id, dto))




