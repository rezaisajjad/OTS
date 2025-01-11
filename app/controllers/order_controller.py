from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db_master, get_db_slave
from app.models.order import Order, OrderScheme, OrderScheme, OrderDB

router = APIRouter()

@router.post("/", response_model=OrderScheme.OrderRead)
def create_order(order: OrderScheme.OrderCreate, db: Session = Depends(get_db_master)):
    new_order = OrderDB.create_order(order, db)
    return new_order

@router.put("/{order_id}", response_model=OrderScheme.OrderRead)
def update_order(order_id: int, order: OrderScheme.OrderCreate, db: Session = Depends(get_db_master)):
    db_order = OrderDB.update_order(order_id, order, db)
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order

@router.get("/{order_id}/status", response_model=dict)
def get_order_status(order_id: int, db: Session = Depends(get_db_slave)):
    db_order = OrderDB.get_order_by_id(order_id, db)
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    return {"order_id": db_order.id, "status": db_order.status}
