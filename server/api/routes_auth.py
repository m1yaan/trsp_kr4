from fastapi import APIRouter

from server.dto.registration import SignupPayload

router = APIRouter(prefix="/api/auth", tags=["auth"])

_signups: list[SignupPayload] = []


@router.post("/signup", status_code=201)
def signup(user: SignupPayload):
    _signups.append(user)
    return {
        "status": "created",
        "username": user.username,
        "email": user.email,
    }
