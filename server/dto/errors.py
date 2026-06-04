from pydantic import BaseModel, Field


class ApiErrorBody(BaseModel):
    detail: str = Field(..., description="Текст ошибки")
    error_type: str = Field(..., description="Код типа ошибки")


class FieldError(BaseModel):
    field: str
    message: str


class ValidationFailureBody(BaseModel):
    detail: str = "Проверка данных не пройдена"
    errors: list[FieldError]
