
from app.database.db import engine, Base
from app.database.models import Lead, LeadActivity

Base.metadata.create_all(bind=engine)

print("Database created successfully!")
print("Tables:", list(Base.metadata.tables.keys()))
