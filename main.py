from fastapi import FastAPI, HTTPException

from database import Base, engine
from response import http_exception_handler
from routers import router

app = FastAPI(
    title="Student Management API"
)

Base.metadata.create_all(bind=engine)

app.include_router(router)

app.add_exception_handler(
    HTTPException,
    http_exception_handler
)
