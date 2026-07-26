# app/services/invoice_service.py
from datetime import datetime, timedelta
from fastapi import HTTPException, status
from app.schemas import InvoiceResponse

class InvoiceService:
    def __init__(self, subscription_repo, plan_repo, invoice_repo, ledger_service):
        self.subscription_repo = subscription_repo
        self.plan_repo = plan_repo
        self.invoice_repo = invoice_repo
        self.ledger_service = ledger_service

    def generate_invoice(self, subscription_id: int):
        sub = self.subscription_repo.get_by_id(subscription_id)
        if not sub or sub.status != "active":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Subscription is inactive or invalid.")

        plan = self.plan_repo.get_by_id(sub.plan_id)
        
        invoice = self.invoice_repo.create(
            subscription_id=sub.id,
            customer_id=sub.customer_id,
            amount_due=plan.price,
            currency=plan.currency,
            status="issued",
            period_start=sub.current_period_start,
            period_end=sub.current_period_end,
            due_date=datetime.utcnow() + timedelta(days=14)
        )

        self.ledger_service.record_entry(
            customer_id=sub.customer_id,
            invoice_id=invoice.id,
            entry_type="invoice_created",
            amount=invoice.amount_due,
            currency=invoice.currency,
            reference_id=f"INV-{invoice.id}",
            description="Invoice issued for subscription"
        )
        return invoice