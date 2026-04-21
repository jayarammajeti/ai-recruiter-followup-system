from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base
from database import engine

Base = declarative_base()

class Recruiter(Base):
    __tablename__ = "recruiters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    company = Column(String)
    last_contacted = Column(String)  # store as YYYY-MM-DD
    followup_days = Column(Integer)

Base.metadata.create_all(bind=engine)