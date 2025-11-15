from fastapi import APIRouter
from password.infrastructure.controllers import password_controller

api_router = APIRouter()
api_router.include_router(password_controller.router, prefix="/password", tags=["Password Evaluation"])