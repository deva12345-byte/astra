# database.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import chromadb


# ==========================
# MySQL Database
# ==========================

DATABASE_URL = DATABASE_URL = "mysql+pymysql://root:@localhost:3306/testdb"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ==========================
# ChromaDB
# ==========================

chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)

student_collection = chroma_client.get_or_create_collection(
    name="student_collection"
)