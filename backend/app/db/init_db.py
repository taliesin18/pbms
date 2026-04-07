from app.db.base import engine, Base

# Import all models so SQLAlchemy sees them
from app.db.models import job
from app.db.models import customer  # IMPORTANT

def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()

