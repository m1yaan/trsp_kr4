from itertools import count
from threading import Lock

from fastapi import APIRouter, HTTPException, Response

from server.dto.account import AccountCreate, AccountRead

router = APIRouter(prefix="/api/accounts", tags=["accounts"])

_storage: dict[int, dict] = {}
_counter = count(start=1)
_lock = Lock()


def clear_accounts() -> None:
    _storage.clear()
    global _counter
    _counter = count(start=1)


def _next_id() -> int:
    with _lock:
        return next(_counter)


@router.post("", response_model=AccountRead, status_code=201)
def add_account(body: AccountCreate):
    account_id = _next_id()
    _storage[account_id] = body.model_dump()
    return {"id": account_id, **_storage[account_id]}


@router.get("/{account_id}", response_model=AccountRead)
def read_account(account_id: int):
    if account_id not in _storage:
        raise HTTPException(status_code=404, detail="Account not found")
    return {"id": account_id, **_storage[account_id]}


@router.delete("/{account_id}", status_code=204)
def remove_account(account_id: int):
    if _storage.pop(account_id, None) is None:
        raise HTTPException(status_code=404, detail="Account not found")
    return Response(status_code=204)
