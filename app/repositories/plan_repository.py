from sqlalchemy.orm import Session
from app.models import Plan

class PlanRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> Plan:
        plan = Plan(**kwargs)
        self.db.add(plan)
        self.db.commit()
        self.db.refresh(plan)
        return plan

    def get_by_id(self, plan_id: int) -> Plan | None:
        return self.db.query(Plan).filter(Plan.id == plan_id).first()

    def list_all(self) -> list[Plan]:
        return self.db.query(Plan).all()

    def update(self, plan_id: int, **kwargs) -> Plan | None:
        plan = self.get_by_id(plan_id)
        if plan:
            for key, value in kwargs.items():
                if value is not None:
                    setattr(plan, key, value)
            self.db.commit()
            self.db.refresh(plan)
        return plan