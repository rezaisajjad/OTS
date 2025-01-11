from .database import Base, engine_master, engine_slave


print("Running::::Base.metadata.create_all(bind=engine_master)")
Base.metadata.create_all(bind=engine_master)
Base.metadata.create_all(bind=engine_slave)