from typing import Optional
from sqlalchemy import Column, Integer, String, ForeignKey, Enum
from enum import Enum as PyEnum
from app.models.database import Base
from sqlalchemy.orm import Session
from pydantic import BaseModel

class OrderStatus(PyEnum):
    pending = "Pending"
    accepted = "Accepted"
    rejected = "Rejected"

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    product = Column(String, nullable=False)
    count = Column(Integer, nullable=False)
    address = Column(String, nullable=False)
    status = Column(Enum(OrderStatus), default=OrderStatus.pending)  # Default is Pending

class OrderScheme:
    # Enum for OrderStatus
    class OrderStatus(str, Enum):
        pending = "Pending"
        accepted = "Accepted"
        rejected = "Rejected"

    # Base schema (shared fields)
    class OrderBase(BaseModel):
        user_id: int
        product: str
        count: int
        address: str
        status: Optional[OrderStatus] = OrderStatus.pending

    # Schema for creating an order (no `id`)
    class OrderCreate(OrderBase):
        pass

    # Schema for reading an order (includes `id`)
    class OrderRead(OrderBase):
        id: int
        class Config:
            orm_mode = True  # Enables ORM mapping for SQLAlchemy models

# Create an order
def create_order(db: Session, user_id: int, product: str, count: int, address: str, status: OrderStatus):
    db_order = Order(user_id=user_id, product=product, count=count, address=address, status=status)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

# Read all orders
def get_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Order).offset(skip).limit(limit).all()

# Get an order by ID
def get_order_by_id(db: Session, order_id: int):
    return db.query(Order).filter(Order.id == order_id).first()

# Update order status
def update_order_status(db: Session, order_id: int, status: OrderStatus):
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if db_order:
        db_order.status = status
        db.commit()
        db.refresh(db_order)
        return db_order
    return None
