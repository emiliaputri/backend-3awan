from sqlalchemy import Column, Integer, String, Text
from config.database import Base


class Customer(Base):
    __tablename__ = "customer"

    id_customer = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nama_customer = Column(String(100), nullable=False)
    no_telp = Column(String(20), nullable=True)
    alamat = Column(Text, nullable=True)


