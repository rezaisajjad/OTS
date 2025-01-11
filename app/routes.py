from fastapi import FastAPI
from app.controllers import main_controller, order_controller

app = FastAPI()

# Include routers from controllers
app.include_router(main_controller.router, prefix="/", tags=["main"])
app.include_router(order_controller.router, prefix="/orders", tags=["orders"])

