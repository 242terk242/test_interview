
from fastapi import FastAPI
from app.api.router import api_router

app = FastAPI(
    title="FastAPI Simple",
    version="0.1.0",
    description="Simple FastAPI with routers, models, and controllers/services" 
)

# Attach the API router under /api
app.include_router(api_router)

