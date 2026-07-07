"""
Module quản lý kết nối Database: khởi tạo Engine, SessionLocal, Base
và cung cấp dependency get_db() cho FastAPI.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://Ntdung:123456@localhost:3306/transport_db"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Dependency quản lý vòng đời Session, đảm bảo luôn đóng kết nối sau khi dùng."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
