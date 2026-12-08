from http import HTTPStatus
from typing import Generic, TypeVar

from flask import Response
from pydantic_core import to_json

from backend.exceptions.DomainException import DomainException


T = TypeVar("T")


class ResponseEntity(Generic[T]):

    def __init__(self, body: T, status: HTTPStatus):
        self.body = body
        self.status = status

    @classmethod
    def ok(cls, body: T, status: HTTPStatus = HTTPStatus.OK) -> Response:
        return cls(body, status)._to_http_response()

    @staticmethod
    def fail(exception: Exception, status: HTTPStatus) -> Response:
        errors = (
            exception.errors
            if isinstance(exception, DomainException)
            else [{"message": str(exception)}]
        )
        return ResponseEntity(
            {"errors": errors}, status
        )._to_http_response()

    def _to_http_response(self) -> Response:
        if self.body is None:
            return Response(status=int(self.status))
        return Response(
            to_json(self.body),
            status=int(self.status),
            mimetype="application/json"
        )
