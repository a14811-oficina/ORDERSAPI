from fastapi import FastAPI
from passlib.context import CryptContext
from dotenv import load_dotenv
import os 

load_dotenv() #carrega todas as variaveis do ambiente
SECRET_KEY = os.getenv("SECRET_KEY")
CRYPT_CONTENT = CryptContext(schemes=["bcrypt"], deprecated="auto")

app = FastAPI()

from auth_routes import auth_router
from orders_routes import orders_router

# Rotas
app.include_router(auth_router) # http://127.0.0.1:8000/auth
app.include_router(orders_router) # http://127.0.0.1:8000/order
