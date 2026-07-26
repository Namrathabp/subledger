from fastapi import HTTPException, status
from app.schemas import PlanCreate
from app.repositories.plan_repository import PlanRepository

class PlanService:
    def __init__(self, plan_repo: PlanRepository):
        self.plan_repo = plan_repo

    def create_plan(self, data: PlanCreate):
        if data.price <= 0:
            raise HTTPException(status_code=400, detail="Plan price must be greater than zero.")
        return self.plan_repo.create(**data.model_dump())

    def list_plans(self):
        return self.plan_repo.list_all()

    def update_plan_status(self, plan_id: int, status_str: str):
        plan = self.plan_repo.get_by_id(plan_id)
        if not plan:
            raise HTTPException(status_code=404, detail="Plan not found.")
        return self.plan_repo.update(plan_id, status=status_str)