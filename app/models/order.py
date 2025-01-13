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


class OrderDB:
    @staticmethod
    def get_order_by_id(order_id: int, db: Session):
        return db.query(Order).filter(Order.id == order_id).first()

    @staticmethod
    def create_order(order_data: OrderScheme.OrderCreate, db: Session) -> Order:
        new_order = Order(
            user_id=order_data.user_id,
            product=order_data.product,
            count=order_data.count,
            address=order_data.address,
            status=order_data.status
        )
        db.add(new_order)
        db.commit()
        db.refresh(new_order)
        return new_order

    @staticmethod
    def update_order(order_id: int, order_data: OrderScheme.OrderCreate, db: Session) -> Order:
        db_order = db.query(Order).filter(Order.id == order_id).first()
        if not db_order:
            return None

        db_order.product = order_data.product or db_order.product
        db_order.count = order_data.count or db_order.count
        db_order.address = order_data.address or db_order.address
        db_order.status = order_data.status or db_order.status

        db.commit()
        db.refresh(db_order)
        return db_order
