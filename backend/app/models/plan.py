from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Plan(Base):
    __tablename__ = "plans"
    id = Column(Integer, primary_key=True)
    code = Column(String(30), unique=True, nullable=False)
    name = Column(String(50), nullable=False)
    price = Column(Float, nullable=False)
    tagline = Column(String(160), nullable=False)
    best_for = Column(String(160), nullable=False)
    max_users = Column(Integer, nullable=False)
    max_projects = Column(Integer, nullable=False)
    features = Column(String(1000), nullable=False)
