from fastapi import APIRouter
from models import user, db
from sqlalchemy.orm import sessionmaker

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") # http://127.0.0.1.800/auth/
async def index():
    return {"message": "Auth router begins here"}