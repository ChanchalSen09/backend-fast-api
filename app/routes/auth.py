from fastapi import APIRouter
from ..auth import create_access_token

router = APIRouter(prefix="/api")

@router.post("/token")
def login():
    token = create_access_token({"user": "admin"})
    return {"access_token": token, "token_type": "bearer"}
