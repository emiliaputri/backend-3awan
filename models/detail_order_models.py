from sqlalchemy import Column, Integer, String, Text, ForeignKey
from config.database import Base

class DetailOrder(Base):
    __tablename__ = "detail_order"

    id_detail_order = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_order = Column(Integer, nullable=False)
    id_menus = Column(Integer, nullable=False)
    jumlah_order = Column(Integer, nullable=False)
    subtotal = Column(Integer, nullable=False)
   
