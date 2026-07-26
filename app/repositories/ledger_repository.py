from sqlalchemy.orm import Session
from app.models import LedgerEntry

class LedgerRepository:
    """Strictly append-only interface. No update or delete methods allowed."""
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> LedgerEntry:
        entry = LedgerEntry(**kwargs)
        self.db.add(entry)
        self.db.commit()
        self.db.refresh(entry)
        return entry

    def list_by_customer_id(self, customer_id: int) -> list[LedgerEntry]:
        return self.db.query(LedgerEntry).filter(LedgerEntry.customer_id == customer_id).all()