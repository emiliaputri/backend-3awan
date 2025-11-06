from sqlalchemy import Column, Integer, String, Text, ForeignKey, Date
from config.database import Base

class Order(Base):
    __tablename__ = "order"

    id_order = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_customer = Column(Integer, nullable=False)
    tanggal_order = Column(Date, nullable=False)
    status_order = Column(String(100), nullable=False)
   
