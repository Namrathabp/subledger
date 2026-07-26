from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas import PaymentRecord, PaymentResponse
from app.repositories.invoice_repository import InvoiceRepository
from app.repositories.payment_repository import PaymentAttemptRepository
from app.repositories.ledger_repository import LedgerRepository
from app.services.payment_service import PaymentService
from app.services.ledger_service import LedgerService

router = APIRouter(prefix="/payments", tags=["Payments"])

def get_payment_service(db: Session = Depends(get_db)):
    ledger_svc = LedgerService(LedgerRepository(db))
    return PaymentService(InvoiceRepository(db), PaymentAttemptRepository(db), ledger_svc)

@router.post("/record", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def record_payment(data: PaymentRecord, service: PaymentService = Depends(get_payment_service)):
    return service.record_payment(
        invoice_id=data.invoice_id,
        amount=data.amount,
        status_str=data.status,
        provider_reference=data.provider_reference,
        failure_reason=data.failure_reason
    )