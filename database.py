from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine

DB_URL = "mysql+pymysql://root:Duy27122007%40@localhost:3306/studentd_db"
engine = create_engine(DB_URL)
Base = declarative_base()

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
