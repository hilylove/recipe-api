from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
import models, schemas

router = APIRouter(
    prefix="/recipes",
    tags=["recipes"]
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.Recipe)
def create_recipe(
    recipe: schemas.RecipeCreate,
    db: Session = Depends(get_db)
):
    db_recipe = models.Recipe(
        title=recipe.title,
        description=recipe.description,
        photo_url=recipe.photo_url,
        steps=recipe.steps,
        ingredients=[ing.dict() for ing in recipe.ingredients],
        cooking_time=recipe.cooking_time,
        tags=recipe.tags,
        source_url=recipe.source_url
    )
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe
