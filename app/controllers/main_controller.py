from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_other():
    return {"message": "Welcome\nsite is ruuning"}
