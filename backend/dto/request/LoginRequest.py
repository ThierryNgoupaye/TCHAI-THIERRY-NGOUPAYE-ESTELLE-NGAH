from pydantic import ConfigDict, EmailStr, Field

from backend.dto.BaseDTO import BaseDTO


class LoginRequest(BaseDTO):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr = Field(max_length=150)
    password: str   = Field(min_length=1, repr=False)
