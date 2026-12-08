from pydantic import ConfigDict, EmailStr, Field, field_validator

from backend.dto.BaseDTO import BaseDTO
from backend.models.User import User


class RegisterRequest(BaseDTO):
    model_config = ConfigDict(extra="forbid")

    name: str       = Field(min_length=1, max_length=100)
    surname: str    = Field(min_length=1, max_length=100)
    email: EmailStr = Field(max_length=150)
    password: str   = Field(min_length=1, repr=False)

    @field_validator("name", "surname", mode="before")
    @classmethod
    def strip_names(cls, value):
        return value.strip() if isinstance(value, str) else value

    def to_model(self, password_hash: str) -> User:
        return User(
            name=self.name,
            surname=self.surname,
            email=self.email,
            password=password_hash
        )
