from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import SessionLocal
from app.models.order import Order, OrderStatus
from app.models import order

router = APIRouter()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_order(user_id: int, product: str, count: int, address: str, db: Session = Depends(get_db)):
    new_order = Order(user_id=user_id, product=product, count=count, address=address)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order

@router.put("/")
def read_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()


@router.put("/{order_id}")
def update_order(order_id: int, product: str = None, count: int = None, address: str = None, status: OrderStatus = None, db: Session = Depends(get_db)):
    # Get the existing order
    db_order = order.get_order_by_id(db, order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Update only the fields that were provided
    if product is not None:
        db_order.product = product
    if count is not None:
        db_order.count = count
    if address is not None:
        db_order.address = address
    if status is not None:
        db_order.status = status
    
    # Commit the changes to the database
    db.commit()
    db.refresh(db_order)

    return db_order

@router.get("/orders/{order_id}/status")
def get_order_status(order_id: int, db: Session = Depends(get_db)):
    # Retrieve the order by its ID
    db_order = order.get_order_by_id(db, order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Return only the status
    return {"order_id": order_id, "status": db_order.status}
