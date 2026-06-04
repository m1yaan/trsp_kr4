from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from server.core.exceptions import CustomExceptionA, CustomExceptionB
from server.dto.errors import ApiErrorBody, FieldError, ValidationFailureBody


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(CustomExceptionA)
    async def on_exception_a(request: Request, exc: CustomExceptionA):
        print(f"[A] {request.url.path}: {exc.message}")
        payload = ApiErrorBody(detail=exc.message, error_type="CustomExceptionA")
        return JSONResponse(status_code=exc.status_code, content=payload.model_dump())

    @app.exception_handler(CustomExceptionB)
    async def on_exception_b(request: Request, exc: CustomExceptionB):
        print(f"[B] {request.url.path}: {exc.message}")
        payload = ApiErrorBody(detail=exc.message, error_type="CustomExceptionB")
        return JSONResponse(status_code=exc.status_code, content=payload.model_dump())

    @app.exception_handler(RequestValidationError)
    async def on_validation_error(request: Request, exc: RequestValidationError):
        print(f"[422] {request.url.path}: {exc.errors()}")
        items: list[FieldError] = []
        for item in exc.errors():
            loc = item.get("loc", ())
            field = ".".join(str(x) for x in loc if x != "body") or "body"
            items.append(FieldError(field=field, message=item.get("msg", "invalid")))
        body = ValidationFailureBody(errors=items)
        return JSONResponse(status_code=422, content=body.model_dump())
