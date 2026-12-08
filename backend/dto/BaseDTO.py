from __future__ import annotations

from typing import Self

from pydantic import BaseModel as PydanticBaseModel, ConfigDict, ValidationError

from backend.exceptions.DomainException import DTOValidationException
from backend.models.BaseModel import BaseModel


class BaseDTO(PydanticBaseModel):
    model_config = ConfigDict(hide_input_in_errors=True)

    @classmethod
    def from_json(cls, data) -> Self:
        try:
            return cls.model_validate_json(data)
        except ValidationError as exception:
            errors: list[dict[str, str]] = []

            for error in exception.errors(
                include_input=False,
                include_url=False,
                include_context=False
            ):
                error_type = error["type"]

                if error_type == "missing":
                    message = "Ce champ est obligatoire."
                elif error_type == "extra_forbidden":
                    message = "Ce champ n'est pas autorisé."
                elif error_type == "json_invalid":
                    message = "Le contenu JSON est invalide."
                elif error_type == "model_type":
                    message = "Un objet JSON est attendu."
                elif error_type.startswith("tchai_"):
                    message = error["msg"]
                else:
                    message = "La valeur fournie est invalide."
                detail = {"message": message}
                if error["loc"]:
                    detail["field"] = ".".join(map(str, error["loc"]))
                errors.append(detail)
            raise DTOValidationException(errors) from None

    @classmethod
    def from_model(cls, model: BaseModel) -> Self:
        return cls.model_validate(model, from_attributes=True)

    def to_json(self) -> str:
        return self.model_dump_json()
