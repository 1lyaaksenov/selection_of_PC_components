from sqlalchemy import Column, Integer, Float, String, JSON
from db import Base


class MLComponent(Base):
    __tablename__ = "ml_components"

    id = Column(Integer, primary_key=True)
    type = Column(String(50), nullable=False)
    name = Column(String(255), nullable=False)
    score = Column(Float)
    raw_json = Column(JSON)


class MLBuild(Base):
    __tablename__ = "ml_builds"

    id = Column(Integer, primary_key=True)

    price = Column(Integer)
    cpu_score = Column(Float)
    gpu_score = Column(Float)
    total_score = Column(Float)

    raw_json = Column(JSON)