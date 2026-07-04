from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:sehaj12345@localhost:5432/API_Notes"

engine = create_engine(DATABASE_URL)
sessionLocal = sessionmaker(bind = engine)
Base = declarative_base()

def get_db():
    db = sessionLocal()

    try:
        yield db

    finally:
        db.close()    
