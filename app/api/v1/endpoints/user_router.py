# routers/user_router.py
from fastapi import APIRouter, Depends
from dependency_injector.wiring import inject, Provide

from app.core.container import Container
from app.schemas.user_schema import UserRequest
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["v1/users"])

@router.post("/")
@inject
def create_user(
    user_request: UserRequest,
    service: UserService = Depends(Provide[Container.user_service])
):
    user = service.create_user(user_request)
    return {"id": user.id, "username": user.username, "email": user.email}


@router.get("/")
@inject
def list_users(
    service: UserService = Depends(Provide[Container.user_service])
):
    return service.list_users()


@router.delete("/{user_id}")
@inject
def delete_user(
    user_id: int,
    service: UserService = Depends(Provide[Container.user_service])
):
    return {"success": service.delete_user(user_id)}
