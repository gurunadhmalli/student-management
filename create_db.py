# create_db.py
from app.database import Base, engine
from app import models  # make sure all models are imported

Base.metadata.create_all(bind=engine)
print("Database and tables created successfully!")
