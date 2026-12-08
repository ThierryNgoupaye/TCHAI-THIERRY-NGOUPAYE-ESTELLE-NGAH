
class DomainException(Exception):
    def __init__(self, message: str, errors: list[dict[str, str]] | None = None):
        super().__init__(message)
        self.errors = errors if errors is not None else [{"message": message}]


class UserNotFoundException(DomainException):
    def __init__(self, message: str = "Utilisateur introuvable."):
        super().__init__(message)


class EmailAlreadyExistsException(DomainException):
    def __init__(self, message: str = "Cette adresse email est déjà utilisée."):
        super().__init__(message)


class InvalidCredentialsException(DomainException):
    def __init__(self, message: str = "Email ou mot de passe incorrect."):
        super().__init__(message)


class InsufficientBalanceException(DomainException):
    def __init__(self, message: str = "Solde insuffisant."):
        super().__init__(message)


class SelfTransactionException(DomainException):
    def __init__(self, message: str = "Impossible de transférer de l'argent à soi-même."):
        super().__init__(message)


class BalanceLimitExceededException(DomainException):
    def __init__(self, message: str = "Solde maximal dépassé."):
        super().__init__(message)


class UnauthorizedTransactionAccessException(DomainException):
    def __init__(self, message: str = "Vous ne pouvez consulter que vos propres transactions."):
        super().__init__(message)


class DTOValidationException(DomainException):
    def __init__(self, errors: list[dict[str, str]]):
        super().__init__("Données invalides.", errors=errors)
