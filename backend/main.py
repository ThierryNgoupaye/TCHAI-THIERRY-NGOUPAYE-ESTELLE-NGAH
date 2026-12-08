import os

from dotenv import load_dotenv
from flask import Flask

from backend.database.database import db
from backend.controllers.ExceptionHandler import register_exception_handlers
from backend.controllers.UserController import UserController
from backend.controllers.TransactionController import TransactionController
from backend.repositories.UserRepository import UserRepository
from backend.repositories.TransactionRepository import TransactionRepository
from backend.repositories.LigneTransactionRepository import LigneTransactionRepository
from backend.security.JWTConfig import configure_jwt
from backend.services.UserService import UserService
from backend.services.TransactionService import TransactionService


def create_app() -> Flask:

    # Configuration
    load_dotenv()

    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Initialisation des extensions
    db.init_app(app)
    configure_jwt(app)
    register_exception_handlers(app)

    # Session SQLAlchemy
    session = db.session

    # Repositories
    user_repository = UserRepository(session)
    transaction_repository = TransactionRepository(session)
    ligne_transaction_repository = LigneTransactionRepository(session)

    # Services
    user_service = UserService(
        user_repository,
        session
    )

    transaction_service = TransactionService(
        user_repository,
        transaction_repository,
        ligne_transaction_repository,
        session
    )

    # Controllers
    user_controller = UserController(user_service)
    transaction_controller = TransactionController(transaction_service)

    # Enregistrement des routes
    app.register_blueprint(user_controller.blueprint)
    app.register_blueprint(transaction_controller.blueprint)

    return app


if __name__ == "__main__":
    application = create_app()
    application.run()