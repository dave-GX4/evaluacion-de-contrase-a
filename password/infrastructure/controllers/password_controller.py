from fastapi import APIRouter, Body
from pydantic import BaseModel

from password.application.usecases.evaluate_password_use_case import EvaluatePasswordUseCase
from password.infrastructure.dependencias import password_repository_instance

router = APIRouter()

evaluate_use_case = EvaluatePasswordUseCase(password_repository_instance)

class PasswordRequest(BaseModel):
    password: str

@router.post("/evaluate")
def evaluate_password(request: PasswordRequest = Body(...)):
    result = evaluate_use_case.execute(request.password)
    return result