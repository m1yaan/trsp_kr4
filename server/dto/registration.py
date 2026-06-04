from typing import Optional

from pydantic import BaseModel, EmailStr, conint, constr


class SignupPayload(BaseModel):
    username: str
    age: conint(gt=18)  # type: ignore[valid-type]
    email: EmailStr
    password: constr(min_length=8, max_length=16)  # type: ignore[valid-type]
    phone: Optional[str] = "Unknown"
