from datetime import datetime
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from sqlalchemy import Engine, text
from app.models.database import engine_master, engine_slave

router = APIRouter()


def check_db_connection(engine: Engine):
    try:
        with engine.begin() as conn:
            conn.execute(text("select 2"))
            with engine.connect() as _:
                print(
                    f"INFO:\tConnection successful - {engine.url.host} - {datetime.now()} ",
                    flush=True,
                )
                return True
    except Exception as e:
        # Handle database connection error
        print(
            f"INFO:\tConnection failed - {engine.url.host} - {datetime.now()}::{str(e)} ",
            flush=True,
        )
        return False


def check_db_running():
    db_m = check_db_connection(engine_master)
    db_s = check_db_connection(engine_slave)
    return db_s and db_m


@router.get("/healthz")
async def health_check():
    """
    Liveness Probe: Check if the app is alive and running.
    """
    return JSONResponse(content={"status": "alive"}, status_code=200)


@router.get("/readiness")
async def readiness_check():
    """
    Readiness Probe: Check if the app is ready to serve traffic.
    """
    if check_db_running():
        return JSONResponse(content={"status": "ready"}, status_code=200)
    else:
        return JSONResponse(content={"status": "not ready"}, status_code=503)


@router.get("/startup")
async def startup_check():
    """
    Startup Probe: Check if the app has finished the startup process.
    """
    if check_db_running():
        return JSONResponse(content={"status": "startup complete"}, status_code=200)
    else:
        return JSONResponse(content={"status": "starting up"}, status_code=503)
