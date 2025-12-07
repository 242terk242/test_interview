from app.models.user import User

class UserSevice:

    def __init__(self):
        self.store = {}

    def get_user(self, payload:User):
        print("SERVICE HERE")
        self.store[payload.username] = payload.email
        print(self.store)
        user = User(username="Stone", email=payload.email)
        return user