"""
Module xử lý logic nghiệp vụ (Service Layer), tách riêng khỏi route.
"""
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from models import ParkingSlotModel
from schema import ParkingSlotCreate


def create_parking_slot_service(payload: ParkingSlotCreate, db: Session) -> ParkingSlotModel:
    """Thêm mới 1 vị trí đỗ xe, rollback nếu slot_code trùng hoặc DB lỗi."""
    new_slot = ParkingSlotModel(
        slot_code=payload.slot_code,
        zone_name=payload.zone_name,
        max_weight=payload.max_weight,
    )
    try:
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"message": "Mã vị trí đỗ xe đã tồn tại", "error": "Bad Request"},
        )
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"message": "Lỗi hệ thống cơ sở dữ liệu", "error": "Internal Server Error"},
        )
    return new_slot


def get_all_parking_slots_service(db: Session) -> list[ParkingSlotModel]:
    """Lấy danh sách toàn bộ vị trí đỗ xe."""
    return db.query(ParkingSlotModel).all()


def get_parking_slot_by_id_service(slot_id: int, db: Session) -> ParkingSlotModel:
    """Lấy chi tiết 1 vị trí đỗ xe theo id, raise 404 nếu không tồn tại."""
    slot = db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()
    if slot is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message": "Parking slot not found", "error": "Not Found"},
        )
    return slot
