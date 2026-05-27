from sqlalchemy import Column, Integer, String, Float
from db import Base

class Restaurant(Base):

    __tablename__ = "restaurant"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(255))


    