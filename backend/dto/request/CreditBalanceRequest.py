from decimal import Decimal

from pydantic import ConfigDict, Field

from backend.dto.BaseDTO import BaseDTO


class CreditBalanceRequest(BaseDTO):
    model_config = ConfigDict(extra="forbid")

    amount: Decimal = Field(
        gt=0,
        max_digits=15,
        decimal_places=2,
        allow_inf_nan=False
    )
