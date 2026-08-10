from fastapi import HTTPException
from models import roomModel
from sqlalchemy.orm import Session 
from schemas import RoomCreateDTO

# Lấy tất cả danh sách
def get_All_room(db: Session):
    return db.query(roomModel).all()

# Lây theo ID
def get_room_by_id(db: Session, room_id: str):
    result = db.query(roomModel).filter(roomModel.id == room_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail="ID ko tồn tại")
    return result

# Xóa phương tiện
def delete_room(room_id: str, db: Session):
    delete_data = get_room_by_id(db, room_id)
    db.delete(delete_data)
    db.commit()
    return delete_data

# Thêm room
def add_new_room(db: Session, room: RoomCreateDTO):
    try: 
        new_room = roomModel(
            room_no = room.room_no,
            price = room.price,
            room_type_id = room.room_type_id
        )
        db.add(new_room) 
        db.commit()
        db.refresh(new_room)
        return new_room
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Lỗi {e}")

# Lấy danh sách theo ID
