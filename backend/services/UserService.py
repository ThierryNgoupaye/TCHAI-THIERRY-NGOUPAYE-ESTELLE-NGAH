from flask_jwt_extended import create_access_token
from sqlalchemy.orm import Session, scoped_session
from werkzeug.security import check_password_hash, generate_password_hash

from backend.dto.request.RegisterRequest import RegisterRequest
from backend.dto.request.LoginRequest import LoginRequest
from backend.dto.request.CreditBalanceRequest import CreditBalanceRequest
from backend.dto.response.UserResponse import UserResponse
from backend.dto.response.LoginResponse import LoginResponse
from backend.dto.response.BalanceResponse import BalanceResponse
from backend.models.User import User
from backend.repositories.UserRepository import UserRepository
from backend.exceptions.DomainException import (
    UserNotFoundException,
    EmailAlreadyExistsException,
    InvalidCredentialsException,
    BalanceLimitExceededException,
)


class UserService:

    def __init__(self, user_repository: UserRepository, session: scoped_session[Session]):
        self._user_repository = user_repository
        self._session = session

    def register(self, request: RegisterRequest) -> UserResponse:
        try:
            if self._user_repository.exists_by_email(request.email):
                raise EmailAlreadyExistsException()

            password_hash = generate_password_hash(request.password)
            user = request.to_model(password_hash)

            self._user_repository.save(user)
            self._session.flush()
            self._session.refresh(user)

            response = UserResponse.from_model(user)
            self._session.commit()
            return response
        except Exception:
            self._session.rollback()
            raise

    def login(self, request: LoginRequest) -> LoginResponse:
        user = self._user_repository.find_by_email(request.email)
        if user is None or not check_password_hash(user.password, request.password):
            raise InvalidCredentialsException()
        return LoginResponse(
            access_token=create_access_token(identity=str(user.id_user))
        )

    def get_balance(self, user_id: int) -> BalanceResponse:
        user = self._user_repository.find_by_id(user_id)
        if user is None:
            raise UserNotFoundException()
        return BalanceResponse.from_model(user)

    def credit_balance(self, user_id: int, request: CreditBalanceRequest) -> BalanceResponse:
        try:
            user = self._user_repository.find_by_id(user_id)
            if user is None:
                raise UserNotFoundException()

            new_balance = user.balance + request.amount
            if new_balance > User.MAX_AUTHORIZED_BALANCE:
                raise BalanceLimitExceededException()

            user.balance = new_balance
            self._session.flush()
            self._session.refresh(user)

            response = BalanceResponse.from_model(user)
            self._session.commit()
            return response

        except Exception:
            self._session.rollback()
            raise
