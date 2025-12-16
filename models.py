from sqlalchemy import Column, Integer, String, Text, JSON
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    photo_url = Column(String, nullable=True)
    steps = Column(JSON, nullable=False)
    ingredients = Column(JSON, nullable=False)
    cooking_time = Column(Integer, nullable=True)
    tags = Column(JSON, nullable=True)
    source_url = Column(String, nullable=True)
