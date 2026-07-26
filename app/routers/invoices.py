from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas import InvoiceGenerate, InvoiceResponse
from app.repositories.subscription_repository import SubscriptionRepository
from app.repositories.plan_repository import PlanRepository
from app.repositories.invoice_repository import InvoiceRepository
from app.repositories.ledger_repository import LedgerRepository
from app.services.invoice_service import InvoiceService
from app.services.ledger_service import LedgerService

router = APIRouter(prefix="/invoices", tags=["Invoices"])

def get_invoice_service(db: Session = Depends(get_db)):
    ledger_svc = LedgerService(LedgerRepository(db))
    return InvoiceService(SubscriptionRepository(db), PlanRepository(db), InvoiceRepository(db), ledger_svc)

@router.post("/generate", response_model=InvoiceResponse, status_code=status.HTTP_201_CREATED)
def generate_invoice(data: InvoiceGenerate, service: InvoiceService = Depends(get_invoice_service)):
    return service.generate_invoice(data.subscription_id)

@router.get("/{invoice_id}", response_model=InvoiceResponse)
def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
    repo = InvoiceRepository(db)
    return repo.get_by_id(invoice_id)