from uuid import uuid4
from sqlalchemy.orm import Session, scoped_session

from backend.dto.request.TransactionRequest import TransactionRequest
from backend.dto.request.TransactionFilterRequest import TransactionFilterRequest
from backend.dto.response.TransactionResponse import TransactionResponse
from backend.models.LigneTransaction import LigneTransaction
from backend.models.User import User
from backend.repositories.UserRepository import UserRepository
from backend.repositories.TransactionRepository import TransactionRepository
from backend.repositories.LigneTransactionRepository import LigneTransactionRepository
from backend.exceptions.DomainException import (
    UserNotFoundException,
    InsufficientBalanceException,
    SelfTransactionException,
    BalanceLimitExceededException,
    UnauthorizedTransactionAccessException,
)


class TransactionService:

    def __init__(self, user_repository: UserRepository, transaction_repository: TransactionRepository, ligne_transaction_repository: LigneTransactionRepository,session: scoped_session[Session]):
        self._user_repository = user_repository
        self._transaction_repository = transaction_repository
        self._ligne_transaction_repository = ligne_transaction_repository
        self._session = session

    def do_transaction(self, sender_id: int, request: TransactionRequest) -> TransactionResponse:
        try:
            receiver_id = request.receiver_id
            amount = request.amount

            if sender_id == receiver_id:
                raise SelfTransactionException()

            sender = self._user_repository.find_by_id(sender_id)
            if sender is None:
                raise UserNotFoundException("Expéditeur introuvable.")

            receiver = self._user_repository.find_by_id(receiver_id)
            if receiver is None:
                raise UserNotFoundException("Destinataire introuvable.")

            if sender.balance < amount:
                raise InsufficientBalanceException()

            if receiver.balance + amount > User.MAX_AUTHORIZED_BALANCE:
                raise BalanceLimitExceededException("Solde maximal du destinataire dépassé.")

            sender.balance -= amount
            receiver.balance += amount

            transaction = request.to_model(str(uuid4()))
            self._transaction_repository.save(transaction)

            ligne = LigneTransaction(
                transaction=transaction,
                sender=sender,
                receiver=receiver
            )
            self._ligne_transaction_repository.save(ligne)
            self._session.flush()

            response = TransactionResponse.from_model(ligne)
            self._session.commit()
            return response

        except Exception:
            self._session.rollback()
            raise

    def get_transactions(self, request: TransactionFilterRequest,*, authenticated_user_id: int) -> list[TransactionResponse]:
        sender_id = request.sender_id
        receiver_id = request.receiver_id
        if authenticated_user_id not in (sender_id, receiver_id):
            raise UnauthorizedTransactionAccessException()
        lignes = self._ligne_transaction_repository.find_by_sender_and_receiver(
            sender_id=sender_id,
            receiver_id=receiver_id
        )
        return [TransactionResponse.from_model(ligne) for ligne in lignes]

    def get_all_transactions(self, user_id: int) -> list[TransactionResponse]:
        lignes = self._ligne_transaction_repository.find_by_user(user_id)
        return [TransactionResponse.from_model(ligne) for ligne in lignes]
