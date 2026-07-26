from sqlalchemy.orm import Session
from app.models import Subscription

class SubscriptionRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> Subscription:
        sub = Subscription(**kwargs)
        self.db.add(sub)
        self.db.commit()
        self.db.refresh(sub)
        return sub

    def get_by_id(self, subscription_id: int) -> Subscription | None:
        return self.db.query(Subscription).filter(Subscription.id == subscription_id).first()

    def get_active_by_customer_and_plan(self, customer_id: int, plan_id: int) -> Subscription | None:
        return self.db.query(Subscription).filter(
            Subscription.customer_id == customer_id,
            Subscription.plan_id == plan_id,
            Subscription.status == "active"
        ).first()

    def list_all(self) -> list[Subscription]:
        return self.db.query(Subscription).all()

    def update(self, subscription_id: int, **kwargs) -> Subscription | None:
        sub = self.get_by_id(subscription_id)
        if sub:
            for key, value in kwargs.items():
                if value is not None:
                    setattr(sub, key, value)
            self.db.commit()
            self.db.refresh(sub)
        return sub