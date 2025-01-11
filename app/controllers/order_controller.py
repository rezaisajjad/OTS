from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import SessionLocal
from app.models.order import Order, OrderScheme, OrderStatus, OrderScheme
from app.models import order

router = APIRouter()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=OrderScheme.OrderRead)
def create_order(order: OrderScheme.OrderCreate, db: Session = Depends(get_db)):
    new_order = Order(
        user_id=order.user_id,
        product=order.product,
        count=order.count,
        address=order.address,
        status=order.status
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


@router.put("/{order_id}", response_model=OrderScheme.OrderRead)
def update_order(order_id: int, order: OrderScheme.OrderCreate, db: Session = Depends(get_db)):
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    db_order.product = order.product or db_order.product
    db_order.count = order.count or db_order.count
    db_order.address = order.address or db_order.address
    db_order.status = order.status or db_order.status

    db.commit()
    db.refresh(db_order)
    return db_order

@router.get("/{order_id}/status", response_model=dict)
def get_order_status(order_id: int, db: Session = Depends(get_db)):
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"order_id": db_order.id, "status": db_order.status}
