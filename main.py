from fastapi import FastAPI
from database import engine
from models import Base
from routers import recipe

Base.metadata.create_all(bind=engine)

app = FastAPI(title="My Recipe API")

app.include_router(recipe.router)
