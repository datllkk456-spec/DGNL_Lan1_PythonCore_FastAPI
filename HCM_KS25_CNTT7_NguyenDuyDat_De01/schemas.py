from pydantic import BaseModel, Field

class RoomCreateDTO(BaseModel): 
    room_no: str = Field(min_length=2, max_length=50)
    price: str = Field(gt=0)
    room_type_id: int
  


