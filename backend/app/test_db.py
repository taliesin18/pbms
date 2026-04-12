from app.db.session import SessionLocal
from app.db.models.customer import Customer
from app.db.models.job import Job
from app.db.init_db import init_db

def test_create_job():
    init_db()
    db = SessionLocal()

    customer = Customer(name="Sample Customer")
    db.add(customer)
    db.commit()
    db.refresh(customer)

    new_job = Job(
        job_name="Print Tarpaulin",
        customer_id=customer.id,
        quantity=100,
        status="pending"
    )
    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    print("Inserted Customer ID:", customer.id)
    print("Inserted Job ID:", new_job.id)

    db.close()

if __name__ == "__main__":
    test_create_job()