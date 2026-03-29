from app.db.base import engine, Base

# Import all models so SQLAlchemy sees them
from app.models import customer, job  # IMPORTANT

def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()