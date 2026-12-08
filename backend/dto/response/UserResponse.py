from decimal import Decimal

from pydantic import Field

from backend.dto.response.UserSummaryResponse import UserSummaryResponse


class UserResponse(UserSummaryResponse):

    balance: Decimal = Field(
        ge=0,
        max_digits=15,
        decimal_places=2,
        allow_inf_nan=False
    )
