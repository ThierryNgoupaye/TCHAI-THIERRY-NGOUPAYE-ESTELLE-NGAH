from decimal import Decimal

from pydantic import Field

from backend.dto.BaseDTO import BaseDTO


class BalanceResponse(BaseDTO):

    balance: Decimal = Field(
        ge=0,
        max_digits=15,
        decimal_places=2,
        allow_inf_nan=False
    )
