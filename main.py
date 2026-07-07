"""
Module khai báo FastAPI App và các route: POST/GET danh sách/GET chi tiết
vị trí đỗ xe. Route chỉ nhận request và trả response, logic nằm ở userService.
"""
from typing import List

from fastapi import Depends, FastAPI, Request, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from exceptions import register_exception_handlers
from response import build_envelope
from schema import ParkingSlotCreate, ParkingSlotResponse
from userService import (
    create_parking_slot_service,
    get_all_parking_slots_service,
    get_parking_slot_by_id_service,
)

Base.metadata.create_all(bind=engine)  # Tạo bảng parking_slots nếu chưa tồn tại

app = FastAPI(title="Parking Slot Management API")

register_exception_handlers(app)


@app.post("/parking-slots", status_code=status.HTTP_201_CREATED)
def create_parking_slot(payload: ParkingSlotCreate, request: Request, db: Session = Depends(get_db)):
    """Thêm mới 1 vị trí đỗ xe."""
    new_slot = create_parking_slot_service(payload, db)
    return build_envelope(
        status_code=status.HTTP_201_CREATED,
        message="Thêm vị trí đỗ xe thành công",
        path=str(request.url.path),
        data=ParkingSlotResponse.model_validate(new_slot, from_attributes=True).model_dump(),
        error=None,
    )


@app.get("/parking-slots")
def get_parking_slots(request: Request, db: Session = Depends(get_db)):
    """Lấy danh sách toàn bộ vị trí đỗ xe."""
    slots = get_all_parking_slots_service(db)
    data = [ParkingSlotResponse.model_validate(s, from_attributes=True).model_dump() for s in slots]
    return build_envelope(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách vị trí đỗ xe thành công",
        path=str(request.url.path),
        data=data,
        error=None,
    )


@app.get("/parking-slots/{slot_id}")
def get_parking_slot_detail(slot_id: int, request: Request, db: Session = Depends(get_db)):
    """Lấy thông tin chi tiết 1 vị trí đỗ xe theo id."""
    slot = get_parking_slot_by_id_service(slot_id, db)
    return build_envelope(
        status_code=status.HTTP_200_OK,
        message="Lấy chi tiết vị trí đỗ xe thành công",
        path=str(request.url.path),
        data=ParkingSlotResponse.model_validate(slot, from_attributes=True).model_dump(),
        error=None,
    )
