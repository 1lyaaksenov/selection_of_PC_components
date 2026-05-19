from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://postgres:qwerty@localhost:5432/PC_build_store"

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(bind=engine)

# 🔥 ВОТ ЭТО ТЫ ЗАБЫЛ
Base = declarative_base()