from fastapi import FastAPI, HTTPException, status, Depends
from database import Base, engine, get_db
from schemas import RoomCreateDTO
from sqlalchemy.orm import Session
import services
from services import add_new_room, get_All_room, get_room_by_id, delete_room

raw_rooms = [ 
    {"room_no": "R301", "type": "deluxe", "price": 1200000, "status": "available"}, 
    {"room_no": " r101 ", "type": "standard", "price": 500000, "status": "available"}, 
    {"room_no": "R202", "type": "suite", "price": 2500000, "status": "occupied"}, 
    {"room_no": "R102", "type": "standard", "price": 600000, "status": "maintenance"}, 
    {"room_no": "R302", "type": "deluxe", "price": 1500000, "status": "available"} 
] 

def clean_and_validate_rooms(room_no:str):   
    clean_room_no = room_no.upper().strip()

app = FastAPI(
    title="hotel_management"
)

Base.metadata.create_all(bind=engine)

# Lấy toàn bộ danh sách  
@app.get("/rooms", status_code=status.HTTP_200_OK)
def get_All_room(db: Session = Depends(get_db)):
    room_data = services.get_All_room(db)
    return {
        "status_code": 200,
        "error": None,
        "message": "Đã lấy danh sách thành công",
        "data": room_data
    }

# Lấy danh sách theo id
@app.get("/rooms/{room_id}", status_code=status.HTTP_200_OK)
def get_room_by_id(room_id: str, db: Session = Depends(get_db)):
    room_data = services.get_room_by_id(db, room_id)
    if not room_data:
        raise HTTPException(status_code=404, detail="Không tìm thấy id")
    return room_data

# Thêm 
@app.post("/rooms", status_code=status.HTTP_201_CREATED)
def create_new_room(rooms: RoomCreateDTO, db: Session = Depends(get_db)):
    room_data = add_new_room(db, rooms)
    return {
        "status_code": 201,
        "message": "Đã thêm thành công",
        "data": room_data
    }

# Xóa
@app.delete("/room-type/{room_id}", status_code=status.HTTP_200_OK)
def delete_room(room_id: str, db: Session = Depends(get_db)):
    vehicle_data = services.delete_room(room_id, db)
    return{
        "status_code": 200,
        "message": "Đã xóa thành công",
        "data": vehicle_data
    }


