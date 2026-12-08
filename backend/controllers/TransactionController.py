from http import HTTPStatus

from flask import Blueprint, Response, request
from pydantic_core import to_json
from werkzeug.exceptions import BadRequest

from backend.controllers.ResponseEntity import ResponseEntity
from backend.dto.request.TransactionFilterRequest import TransactionFilterRequest
from backend.dto.request.TransactionRequest import TransactionRequest
from backend.security.Authentication import authenticated
from backend.services.TransactionService import TransactionService


class TransactionController:

    def __init__(self, transaction_service: TransactionService):
        self._transaction_service = transaction_service
        self.blueprint = Blueprint("transactions", __name__, url_prefix="/transactions")
        self._register_routes()

    def _register_routes(self) -> None:
        self.blueprint.add_url_rule("",     view_func=self.do_transaction,       methods=["POST"])
        self.blueprint.add_url_rule("",     view_func=self.get_transactions,     methods=["GET"])
        self.blueprint.add_url_rule("/all", view_func=self.get_all_transactions, methods=["GET"])

    @authenticated
    def do_transaction(self, user_id: int) -> Response:
        dto = TransactionRequest.from_json(request.get_data())
        return ResponseEntity.ok(self._transaction_service.do_transaction(user_id, dto), HTTPStatus.CREATED)

    @authenticated
    def get_transactions(self, user_id: int) -> Response:
        if any(len(values) != 1 for _, values in request.args.lists()):
            raise BadRequest("Chaque paramètre de recherche doit être unique.")
        dto = TransactionFilterRequest.from_json(to_json(request.args.to_dict(flat=True)))
        return ResponseEntity.ok(self._transaction_service.get_transactions(dto, authenticated_user_id=user_id))

    @authenticated
    def get_all_transactions(self, user_id: int) -> Response:
        return ResponseEntity.ok(self._transaction_service.get_all_transactions(user_id))
