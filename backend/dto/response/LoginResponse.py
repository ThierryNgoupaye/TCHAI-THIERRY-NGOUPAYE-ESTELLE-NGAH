from pydantic import Field

from backend.dto.BaseDTO import BaseDTO


class LoginResponse(BaseDTO):

    access_token: str = Field(min_length=1)
