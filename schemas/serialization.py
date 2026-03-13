from typing import TypeVar

from pydantic import BaseModel

from schemas.validation import validate_payload

ModelType = TypeVar("ModelType", bound=BaseModel)


def model_to_dict(model: BaseModel) -> dict:
    return model.model_dump(mode="json")


def model_to_json(model: BaseModel) -> str:
    return model.model_dump_json(indent=2)


def model_from_dict(model_type: type[ModelType], payload: dict) -> ModelType:
    return validate_payload(model_type, payload)


def model_from_json(model_type: type[ModelType], payload: str) -> ModelType:
    return model_type.model_validate_json(payload)
