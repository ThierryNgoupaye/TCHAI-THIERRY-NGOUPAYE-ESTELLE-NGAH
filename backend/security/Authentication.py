from functools import wraps

from flask_jwt_extended import (
    create_access_token,
    get_jwt_identity,
    verify_jwt_in_request,
)
from flask_jwt_extended.exceptions import JWTDecodeError, NoAuthorizationError


def generate_token(user_id: int) -> str:
    if type(user_id) is not int or user_id <= 0:
        raise ValueError("Un identifiant utilisateur entier positif est attendu.")
    return create_access_token(identity=str(user_id))


def authenticated(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if verify_jwt_in_request() is None:
            raise NoAuthorizationError("Authentification requise.")

        identity = get_jwt_identity()
        try:
            user_id = int(identity)
        except (TypeError, ValueError) as exception:
            raise JWTDecodeError("Identifiants invalids, impossible de vérifier l'identité.") from exception

        if not isinstance(identity, str) or user_id <= 0:
            raise JWTDecodeError("Identité JWT invalide.")

        kwargs["user_id"] = user_id
        return function(*args, **kwargs)
    return wrapper
