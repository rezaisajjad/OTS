from fastapi import APIRouter, Request
from datetime import datetime

router = APIRouter()


@router.get("/")
def get_other(req: Request) -> str:
    text = ["Welcome site is ruuning", f"Current time: {datetime.now()}", f"{req.client.host}:{req.client.port}"]
    text = '        '.join(text)
    return text
