from fastapi import APIRouter, FastAPI, HTTPException
from app.models.user import User
from app.services.users_service import UserSevice

app = FastAPI()
router = APIRouter()
service = UserSevice()

@router.get("/", tags=["users"])
async def read_users():

    return [{"username": "Rick"}, {"username": "Morty"}]

@router.post("/update", response_model=User, tags=["users_update"])
async def update_users():
    payload = service.get_user(User(username="Dude", email="Stone@gmail.com"))
    try:
        return payload
    except KeyError:
        raise HTTPException(status_code=404, detail="User not found")
    except:
        raise Exception("There was an issue")

app.include_router(router)