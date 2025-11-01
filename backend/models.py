from sqlalchemy import Column, Integer, String, Text
from .database import Base


class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200))
    city = Column(String(100))
    email = Column(String(200))


class Orders(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer)
    order_date = Column(String(50))
    total = Column(String(50))