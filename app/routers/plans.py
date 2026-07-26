from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas import PlanCreate, PlanResponse
from app.repositories.plan_repository import PlanRepository
from app.services.plan_service import PlanService

router = APIRouter(prefix="/plans", tags=["Plans"])

def get_plan_service(db: Session = Depends(get_db)):
    return PlanService(PlanRepository(db))

@router.post("", response_model=PlanResponse, status_code=status.HTTP_201_CREATED)
def create_plan(data: PlanCreate, service: PlanService = Depends(get_plan_service)):
    return service.create_plan(data)

@router.get("", response_model=list[PlanResponse])
def list_plans(service: PlanService = Depends(get_plan_service)):
    return service.list_plans()

@router.patch("/{plan_id}", response_model=PlanResponse)
def update_plan_status(plan_id: int, status: str, service: PlanService = Depends(get_plan_service)):
    return service.update_plan_status(plan_id, status)