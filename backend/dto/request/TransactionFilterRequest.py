from typing import Self

from pydantic import ConfigDict, Field, model_validator

from backend.dto.BaseDTO import BaseDTO


class TransactionFilterRequest(BaseDTO):
    model_config = ConfigDict(extra="forbid")

    sender_id:   int | None   = Field(default=None, gt=0)
    receiver_id: int | None = Field(default=None, gt=0)

    @model_validator(mode="after")
    def validate_filters(self) -> Self:
        if self.sender_id is None and self.receiver_id is None:
            raise ValueError("Au moins l'identifiant de l'émetteur ou du bénéficiaire de la transaction doit être renseigné.")
        return self
