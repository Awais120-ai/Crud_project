from fastapi import FastAPI
from config.database import engine, Base
from routes.user_routes import router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router)
