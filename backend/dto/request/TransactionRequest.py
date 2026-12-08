from datetime import datetime, timezone
from decimal import Decimal

from pydantic import ConfigDict, Field

from backend.dto.BaseDTO import BaseDTO
from backend.models.Transaction import Transaction


class TransactionRequest(BaseDTO):
    model_config = ConfigDict(extra="forbid")

    receiver_id: int = Field(gt=0)
    amount: Decimal  = Field(
        gt=0,
        max_digits=15,
        decimal_places=2,
        allow_inf_nan=False
    )

    def to_model(self, transaction_id: str) -> Transaction:
        return Transaction(
            id_transaction=transaction_id,
            amount=self.amount,
            date=datetime.now(timezone.utc)
        )
