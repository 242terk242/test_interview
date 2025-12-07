from fastapi import APIRouter, FastAPI
from app.api.controllers.users_controller import router as users_router

api_router = APIRouter()

@api_router.get("/")
async def root_router():
    return {"message": "Hello World"}

# Health check
@api_router.get("/health")
def health():
    return {"status": "ok"}


api_router.include_router(users_router, prefix="/users", tags=["users"])
