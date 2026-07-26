from sqlalchemy.orm import Session
from app.models import PaymentAttempt

class PaymentAttemptRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> PaymentAttempt:
        attempt = PaymentAttempt(**kwargs)
        self.db.add(attempt)
        self.db.commit()
        self.db.refresh(attempt)
        return attempt

    def list_by_invoice_id(self, invoice_id: int) -> list[PaymentAttempt]:
        return self.db.query(PaymentAttempt).filter(PaymentAttempt.invoice_id == invoice_id).all()