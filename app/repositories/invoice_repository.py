from sqlalchemy.orm import Session
from app.models import Invoice

class InvoiceRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> Invoice:
        invoice = Invoice(**kwargs)
        self.db.add(invoice)
        self.db.commit()
        self.db.refresh(invoice)
        return invoice

    def get_by_id(self, invoice_id: int) -> Invoice | None:
        return self.db.query(Invoice).filter(Invoice.id == invoice_id).first()

    def update(self, invoice_id: int, **kwargs) -> Invoice | None:
        invoice = self.get_by_id(invoice_id)
        if invoice:
            for key, value in kwargs.items():
                if value is not None:
                    setattr(invoice, key, value)
            self.db.commit()
            self.db.refresh(invoice)
        return invoice