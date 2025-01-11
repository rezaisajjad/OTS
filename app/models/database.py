from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import MASTER_DB_URI, SLAVE_DB_URI
from typing import Generator

# SQLAlchemy Database Engines
engine_master = create_engine(MASTER_DB_URI, pool_size=5, max_overflow=10)
engine_slave = create_engine(SLAVE_DB_URI, pool_size=5, max_overflow=10)

# Session creators for both Master and Slave
SessionLocalMaster = sessionmaker(autocommit=False, autoflush=False, bind=engine_master)
SessionLocalSlave = sessionmaker(autocommit=False, autoflush=False, bind=engine_slave)

Base = declarative_base()

# Dependency function to get session for the Master (write)
def get_db_master() -> Generator:
    db = SessionLocalMaster()
    try:
        yield db
    finally:
        db.close()

# Dependency function to get session for the Slave (read)
def get_db_slave() -> Generator:
    db = SessionLocalSlave()
    try:
        yield db
    finally:
        db.close()
