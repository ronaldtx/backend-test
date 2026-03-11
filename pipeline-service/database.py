import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL")

engine = None

for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        conn = engine.connect()
        conn.close()
        print("Database connected!")
        break
    except Exception:
        print("Waiting for database...")
        time.sleep(3)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()