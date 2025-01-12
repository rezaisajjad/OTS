from fastapi import APIRouter, Request
from datetime import datetime
router = APIRouter()

@router.get("/")
def get_other(req:Request) -> str:
    text = []
    text.append("Welcome site is ruuning")
    text.append(f"Current time: {datetime.now()}")
    text.append(f"{req.client.host}:{req.client.port}")
    text = '        '.join(text)
    return text
