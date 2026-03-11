import requests
from sqlalchemy.orm import Session
from models.customer import Customer

FLASK_API = "http://mock-server:5000/api/customers"

def ingest_customers(db: Session):

    page = 1
    limit = 10
    processed = 0

    while True:

        r = requests.get(FLASK_API, params={"page": page, "limit": limit})
        data = r.json()

        customers = data["data"]

        if not customers:
            break

        for c in customers:

            existing = db.query(Customer).filter_by(
                customer_id=c["customer_id"]
            ).first()

            if existing:
                for k,v in c.items():
                    setattr(existing, k, v)
            else:
                db.add(Customer(**c))

            processed += 1

        db.commit()

        if page * limit >= data["total"]:
            break

        page += 1

    return processed