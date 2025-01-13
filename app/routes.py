from fastapi import FastAPI,APIRouter
from app.controllers import main_controller, order_controller, probe_controller

app = FastAPI()
router = APIRouter()

# Include routers from controllers
router.include_router(order_controller.router, prefix="/orders", tags=["orders"])
router.include_router(probe_controller.router, prefix="/probes", tags=["probes"])


app.include_router(main_controller.router, prefix="", tags=["main"])
app.include_router(router, prefix="/api", tags=["api"])