from .database import Base, engine
from .order import Order

Base.metadata.create_all(bind=engine)
