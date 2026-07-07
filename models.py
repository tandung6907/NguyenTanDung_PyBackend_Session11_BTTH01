"""
Module định nghĩa Model ánh xạ bảng parking_slots trong MySQL.
"""
from sqlalchemy import Boolean, Column, Integer, String

from database import Base


class ParkingSlotModel(Base):
    __tablename__ = "parking_slots"

    id = Column(Integer, primary_key=True, autoincrement=True)
    slot_code = Column(String(50), unique=True, nullable=False)
    zone_name = Column(String(255), nullable=False)
    max_weight = Column(Integer, nullable=False)
    is_available = Column(Boolean, default=True, nullable=False)
