from fastapi import APIRouter, Depends, HTTPEexception
from models import User, db
from sqlalchemy.orm import sessionmaker
from dependencia import get_session
from main import CRYPT_CONTENT
from schemas import UserSchema

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") # http://127.0.0.1:800/auth/
async def index():
    return {"message": "Auth router begins here"}


@auth_router.post("/register")
async def register(name: str, email: str, password: str, session = Depends(get_session)):
    # Abrir uma sessão
    Session = sessionmaker(bind=db)
    session = Session()

    # Saber se já tenho na tabela de utilizadores um utilizador
    # com este email
    user = session.query(User).filter(User.email==email).first()

    if user: # Se já existe o utilizador
        raise HTTPEexception(status_code=400,detail="An user with this email address already exists")
    else:
        password_crypt = CRYPT_CONTENT.hash(password)
        new_user  = User(u.name,u.email,password_crypt)
        session.add(new_user)
        session.commit()
        return { "message": "User registered with success" }