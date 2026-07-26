from fastapi import HTTPException

class PaymentService:
    def __init__(self, invoice_repo, payment_attempt_repo, ledger_service):
        self.invoice_repo = invoice_repo
        self.payment_attempt_repo = payment_attempt_repo
        self.ledger_service = ledger_service

    def record_payment(self, invoice_id: int, amount, status_str: str, provider_reference: str, failure_reason: str = None):
        invoice = self.invoice_repo.get_by_id(invoice_id)
        if not invoice:
            raise HTTPException(status_code=404, detail="Invoice not found.")

        unpaid_balance = invoice.amount_due - invoice.amount_paid

        if status_str == "success":
            if amount > unpaid_balance:
                raise HTTPException(status_code=400, detail="Payment amount exceeds remaining unpaid balance.")

            new_amount_paid = invoice.amount_paid + amount
            new_status = "paid" if new_amount_paid == invoice.amount_due else "partially_paid"
            self.invoice_repo.update(invoice.id, amount_paid=new_amount_paid, status=new_status)

        attempt = self.payment_attempt_repo.create(
            invoice_id=invoice.id,
            amount=amount,
            status=status_str,
            provider_reference=provider_reference,
            failure_reason=failure_reason
        )

        ledger_type = "payment_success" if status_str == "success" else "payment_failure"
        self.ledger_service.record_entry(
            customer_id=invoice.customer_id,
            invoice_id=invoice.id,
            entry_type=ledger_type,
            amount=amount,
            currency=invoice.currency,
            reference_id=f"PAY-{attempt.id}",
            description=f"Payment attempt {status_str}"
        )

        return attempt