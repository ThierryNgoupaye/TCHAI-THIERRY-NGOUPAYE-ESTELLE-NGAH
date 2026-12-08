from http import HTTPStatus

from flask import Flask, Response, current_app
from werkzeug.exceptions import HTTPException, InternalServerError

from backend.controllers.ResponseEntity import ResponseEntity
from backend.exceptions.DomainException import (
    DomainException,
    DTOValidationException,
    UserNotFoundException,
    EmailAlreadyExistsException,
    InvalidCredentialsException,
    InsufficientBalanceException,
    SelfTransactionException,
    BalanceLimitExceededException,
    UnauthorizedTransactionAccessException
)


EXCEPTION_STATUS : dict[type[DomainException], HTTPStatus] = {
    DTOValidationException: HTTPStatus.BAD_REQUEST,
    UserNotFoundException: HTTPStatus.NOT_FOUND,
    EmailAlreadyExistsException: HTTPStatus.CONFLICT,
    InvalidCredentialsException: HTTPStatus.UNAUTHORIZED,
    InsufficientBalanceException: HTTPStatus.UNPROCESSABLE_ENTITY,
    SelfTransactionException: HTTPStatus.UNPROCESSABLE_ENTITY,
    BalanceLimitExceededException: HTTPStatus.UNPROCESSABLE_ENTITY,
    UnauthorizedTransactionAccessException: HTTPStatus.FORBIDDEN
}


def handle_domain_exception(exception: DomainException) -> Response:
    status = EXCEPTION_STATUS.get(type(exception))
    if status is None:
        current_app.logger.error(
            "Exception métier non associée à un statut HTTP.",
            exc_info=exception
        )
        return handle_internal_error(InternalServerError())
    return ResponseEntity.fail(exception, status)


def handle_http_exception(exception: HTTPException) -> Response:
    response = exception.get_response()
    if response.status_code >= 500:
        message = "Une erreur interne est survenue."
    else:
        message = exception.description
    entity = ResponseEntity.fail(Exception(message), HTTPStatus(response.status_code))
    response.set_data(entity.get_data())
    response.mimetype = entity.mimetype
    return response


def handle_internal_error(exception: InternalServerError) -> Response:
    return ResponseEntity.fail(
        Exception("Une erreur interne est survenue."),
        HTTPStatus.INTERNAL_SERVER_ERROR
    )


def register_exception_handlers(app: Flask) -> None:
    app.register_error_handler(DomainException, handle_domain_exception)
    app.register_error_handler(HTTPException, handle_http_exception)
    app.register_error_handler(InternalServerError, handle_internal_error)
