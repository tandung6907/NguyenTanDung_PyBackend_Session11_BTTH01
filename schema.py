"""
Module định nghĩa Schema (Pydantic) validate dữ liệu vào/ra API.
"""
from pydantic import BaseModel, Field


class ParkingSlotCreate(BaseModel):
    """Dữ liệu client gửi lên khi tạo mới 1 vị trí đỗ xe."""

    slot_code: str = Field(..., min_length=1, max_length=50)
    zone_name: str = Field(..., min_length=3, max_length=255)
    max_weight: int = Field(..., gt=0)


class ParkingSlotResponse(BaseModel):
    """Dữ liệu trả về cho client, phản ánh đúng bảng parking_slots."""

    id: int
    slot_code: str
    zone_name: str
    max_weight: int
    is_available: bool
