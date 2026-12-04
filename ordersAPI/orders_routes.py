from fastapi import APIRouter
from fastapi import APIRouter, Depends, HTTPEexception
from models import Order, db
from sqlalchemy.orm import sessionmaker
from dependencia import get_session
from schemas import Orderschema

orders_router = APIRouter(prefix="/orders", tags=["orders"])

@orders_router.get("/") # http://127.0.0.1:800/orders/
async def index():
    return {"message": "Order router begins here"}

@orders_router.post("/register_order")
async def register_order(o: Orderschema,session = Depends(get_session))
    new_order = Order(o.user_id)
    session.add(new_order)
    session:commit()
    return{"message": "Order created with sucess"}