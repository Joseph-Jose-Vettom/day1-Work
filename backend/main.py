"""FastAPI application entrypoint.

Initializes database tables and mounts routers for authentication and user
operations.
"""

from fastapi import FastAPI
from auth import router as auth_router
from users import router as users_router
from database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(users_router)
