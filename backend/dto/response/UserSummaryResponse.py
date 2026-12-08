from pydantic import EmailStr, Field

from backend.dto.BaseDTO import BaseDTO


class UserSummaryResponse(BaseDTO):

    id_user: int      = Field(gt=0)
    name:    str      = Field(min_length=1, max_length=100)
    surname: str      = Field(min_length=1, max_length=100)
    email:   EmailStr = Field(max_length=150)
