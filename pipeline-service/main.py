from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models.customer import Customer
from services.ingestion import ingest_customers
from database import Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/api/ingest")
def ingest(db: Session = Depends(get_db)):

    processed = ingest_customers(db)

    return {
        "status": "success",
        "records_processed": processed
    }

@app.get("/api/customers")
def customers(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):

    start = (page-1)*limit

    data = db.query(Customer).offset(start).limit(limit).all()

    return data

@app.get("/api/customers/{customer_id}")
def customer(customer_id: str, db: Session = Depends(get_db)):

    c = db.query(Customer).filter_by(customer_id=customer_id).first()

    if not c:
        raise HTTPException(404)

    return c

@app.get("/api/health")
def health():
    return {"status": "ok"}