from pydantic import BaseModel


class AccountCreate(BaseModel):
    username: str
    age: int


class AccountRead(BaseModel):
    id: int
    username: str
    age: int
