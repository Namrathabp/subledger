import pytest
from decimal import Decimal
from pydantic import ValidationError
from fastapi import HTTPException
from app.schemas import PlanCreate
from app.services.payment_service import PaymentService

@pytest.fixture
def mock_payment_service(mocker):
    """Fixture to supply a PaymentService instance with mocked dependencies."""
    invoice_repo = mocker.Mock()
    payment_attempt_repo = mocker.Mock()
    ledger_service = mocker.Mock()
    return PaymentService(
        invoice_repo=invoice_repo,
        payment_attempt_repo=payment_attempt_repo,
        ledger_service=ledger_service
    )

def test_rule_plan_price_must_be_greater_than_zero():
    """Rule 1: Plan price must be > 0"""
    with pytest.raises(ValidationError):
        PlanCreate(name="Basic", price=Decimal("0.00"), billing_cycle="monthly")

def test_rule_payment_cannot_exceed_unpaid_amount(mocker, mock_payment_service):
    """Rule 2: Payment cannot exceed remaining unpaid balance"""
    mock_invoice = mocker.Mock(
        id=1, 
        amount_due=Decimal("100.00"), 
        amount_paid=Decimal("50.00"), 
        customer_id=10, 
        currency="USD"
    )
    mock_payment_service.invoice_repo.get_by_id.return_value = mock_invoice

    with pytest.raises(HTTPException) as exc_info:
        mock_payment_service.record_payment(
            invoice_id=1, 
            amount=Decimal("60.00"), 
            status_str="success", 
            provider_reference="ref_123"
        )
    
    assert exc_info.value.status_code == 400
    assert "exceeds" in exc_info.value.detail

def test_rule_failed_payment_does_not_increase_amount_paid(mocker, mock_payment_service):
    """Rule 3: Failed payments do not update amount_paid"""
    mock_invoice = mocker.Mock(
        id=1, 
        amount_due=Decimal("100.00"), 
        amount_paid=Decimal("0.00"), 
        customer_id=10, 
        currency="USD"
    )
    mock_payment_service.invoice_repo.get_by_id.return_value = mock_invoice

    mock_payment_service.record_payment(
        invoice_id=1, 
        amount=Decimal("50.00"), 
        status_str="failed", 
        provider_reference="ref_fail", 
        failure_reason="Insufficient funds"
    )

    mock_payment_service.invoice_repo.update.assert_not_called()