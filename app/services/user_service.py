# services/user_service.py
from typing import Sequence

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserRequest


class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create_user(self, user_request : UserRequest) -> User:

        user = User(
            username=user_request.username,
            email=user_request.email,
            password=user_request.password,
            phone=user_request.phone,
        )

        return self.repo.create(user)

    def list_users(self) -> Sequence[User]:
        return self.repo.list_all()

    def delete_user(self, user_id: int) -> bool:
        return self.repo.delete(user_id)
