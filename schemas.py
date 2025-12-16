from pydantic import BaseModel
from typing import List, Optional

class Ingredient(BaseModel):
    name: str
    quantity: Optional[float] = None
    unit: Optional[str] = None

class RecipeBase(BaseModel):
    title: str
    description: Optional[str] = None
    photo_url: Optional[str] = None
    steps: List[str]
    ingredients: List[Ingredient]
    cooking_time: Optional[int] = None
    tags: Optional[List[str]] = None
    source_url: Optional[str] = None

class RecipeCreate(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: int

    class Config:
        orm_mode = True
