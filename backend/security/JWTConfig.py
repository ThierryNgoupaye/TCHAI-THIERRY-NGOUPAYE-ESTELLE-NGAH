import os
from datetime import timedelta
from http import HTTPStatus

from flask import Flask, Response
from flask_jwt_extended import JWTManager

from backend.controllers.ResponseEntity import ResponseEntity


def configure_jwt(app: Flask) -> JWTManager:
    secret_key = os.environ.get("JWT_SECRET_KEY")

    if not secret_key or len(secret_key.encode("utf-8")) < 32:
        raise RuntimeError("JWT_SECRET_KEY doit contenir au moins 32 octets. Utilisez une clé générée aléatoirement.")

    app.config.update(
        JWT_SECRET_KEY=secret_key,
        JWT_ALGORITHM="HS256",
        JWT_DECODE_ALGORITHMS=["HS256"],
        JWT_ACCESS_TOKEN_EXPIRES=timedelta(minutes=15),
        JWT_TOKEN_LOCATION=["headers"],
        JWT_HEADER_NAME="Authorization",
        JWT_HEADER_TYPE="Bearer",
    )

    jwt = JWTManager(app)

    def authentication_failure(message: str) -> Response:
        response = ResponseEntity.fail(Exception(message), HTTPStatus.UNAUTHORIZED)
        response.headers["WWW-Authenticate"] = "Bearer"
        return response

    @jwt.unauthorized_loader
    def handle_missing_token(reason: str) -> Response:
        return authentication_failure("Veuillez vous authentifier !")

    @jwt.invalid_token_loader
    def handle_invalid_token(reason: str) -> Response:
        return authentication_failure("Le token de connexion utilisé est invalide.")

    @jwt.expired_token_loader
    def handle_expired_token(jwt_header: dict, jwt_data: dict) -> Response:
        return authentication_failure("Votre session a expiré, veuillez vous reconnecter !")

    return jwt
