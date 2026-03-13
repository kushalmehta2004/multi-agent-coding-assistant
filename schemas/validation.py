from typing import TypeVar

from pydantic import BaseModel, ValidationError

ModelType = TypeVar("ModelType", bound=BaseModel)


def validate_payload(model_type: type[ModelType], payload: dict) -> ModelType:
    try:
        return model_type.model_validate(payload)
    except ValidationError as error:
        raise ValueError(f"Invalid payload for {model_type.__name__}") from error


def ensure_instance(model_type: type[ModelType], value: ModelType | dict) -> ModelType:
    if isinstance(value, model_type):
        return value
    if isinstance(value, dict):
        return validate_payload(model_type, value)
    raise TypeError(f"Expected {model_type.__name__} or dict, got {type(value).__name__}")
