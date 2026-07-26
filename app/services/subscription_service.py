from datetime import datetime, timedelta
from fastapi import HTTPException, status
from app.repositories.subscription_repository import SubscriptionRepository
from app.repositories.plan_repository import PlanRepository

class SubscriptionService:
    def __init__(self, subscription_repo: SubscriptionRepository, plan_repo: PlanRepository):
        self.subscription_repo = subscription_repo
        self.plan_repo = plan_repo

    def create_subscription(self, customer_id: int, plan_id: int):
        plan = self.plan_repo.get_by_id(plan_id)
        if not plan or plan.status != "active":
            raise HTTPException(status_code=400, detail="Cannot subscribe to an inactive or non-existent plan.")

        existing_active = self.subscription_repo.get_active_by_customer_and_plan(customer_id, plan_id)
        if existing_active:
            raise HTTPException(status_code=400, detail="Customer already has an active subscription to this plan.")

        start_date = datetime.utcnow()
        days_map = {"monthly": 30, "quarterly": 90, "yearly": 365}
        duration = days_map.get(plan.billing_cycle, 30)

        return self.subscription_repo.create(
            customer_id=customer_id,
            plan_id=plan_id,
            status="active",
            start_date=start_date,
            current_period_start=start_date,
            current_period_end=start_date + timedelta(days=duration)
        )

    def cancel_subscription(self, subscription_id: int):
        sub = self.subscription_repo.get_by_id(subscription_id)
        if not sub or sub.status != "active":
            raise HTTPException(status_code=400, detail="Subscription is already inactive or not found.")

        return self.subscription_repo.update(
            subscription_id,
            status="cancelled",
            cancelled_at=datetime.utcnow()
        )