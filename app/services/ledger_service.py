from app.repositories.ledger_repository import LedgerRepository

class LedgerService:
    def __init__(self, ledger_repo: LedgerRepository):
        self.ledger_repo = ledger_repo

    def record_entry(self, customer_id: int, invoice_id: int, entry_type: str, amount, currency: str, reference_id: str, description: str):
        return self.ledger_repo.create(
            customer_id=customer_id,
            invoice_id=invoice_id,
            entry_type=entry_type,
            amount=amount,
            currency=currency,
            reference_id=reference_id,
            description=description
        )

    def get_customer_ledger(self, customer_id: int):
        return self.ledger_repo.list_by_customer_id(customer_id)