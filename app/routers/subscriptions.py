from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas import SubscriptionCreate, SubscriptionResponse
from app.repositories.subscription_repository import SubscriptionRepository
from app.repositories.plan_repository import PlanRepository
from app.services.subscription_service import SubscriptionService

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])

def get_subscription_service(db: Session = Depends(get_db)):
    return SubscriptionService(SubscriptionRepository(db), PlanRepository(db))

@router.post("", response_model=SubscriptionResponse, status_code=status.HTTP_201_CREATED)
def create_subscription(data: SubscriptionCreate, service: SubscriptionService = Depends(get_subscription_service)):
    return service.create_subscription(data.customer_id, data.plan_id)

@router.patch("/{subscription_id}/cancel", response_model=SubscriptionResponse)
def cancel_subscription(subscription_id: int, service: SubscriptionService = Depends(get_subscription_service)):
    return service.cancel_subscription(subscription_id)