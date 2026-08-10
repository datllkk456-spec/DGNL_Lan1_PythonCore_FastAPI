from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database import Base

class roomTypesModel(Base):
    __tablename__ = "room_types"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), max=50, unique=True, nullable=False)
    
    
class roomModel(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, autoincrement=True,index=True)
    room_no = Column(String(10), unique=True, nullable=False)
    price = Column(Float, nullable=False)
    room_type_id = Column(Integer)
    ForeignKey(room_type_id)

    



