from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import datetime
from decimal import Decimal

# Plan Schemas
class PlanCreate(BaseModel):
    name: str
    description: Optional[str] = None
    billing_cycle: str # monthly, quarterly, yearly
    price: Decimal = Field(gt=0, description="Plan price must be greater than 0")
    currency: str = "USD"

class PlanResponse(PlanCreate):
    id: int
    status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

# Customer Schemas
class CustomerCreate(BaseModel):
    name: str
    email: EmailStr
    company_name: Optional[str] = None

class CustomerResponse(CustomerCreate):
    id: int
    status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

# Subscription Schemas
class SubscriptionCreate(BaseModel):
    customer_id: int
    plan_id: int

class SubscriptionResponse(BaseModel):
    id: int
    customer_id: int
    plan_id: int
    status: str
    start_date: datetime
    current_period_start: datetime
    current_period_end: datetime
    model_config = ConfigDict(from_attributes=True)

# Invoice Schemas
class InvoiceGenerate(BaseModel):
    subscription_id: int

class InvoiceResponse(BaseModel):
    id: int
    subscription_id: int
    customer_id: int
    amount_due: Decimal
    amount_paid: Decimal
    currency: str
    status: str
    period_start: datetime
    period_end: datetime
    due_date: datetime
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

# Payment Schemas
class PaymentRecord(BaseModel):
    invoice_id: int
    amount: Decimal = Field(gt=0)
    currency: str = "USD"
    status: str # success, failed
    provider_reference: Optional[str] = None
    failure_reason: Optional[str] = None

class PaymentResponse(BaseModel):
    id: int
    invoice_id: int
    amount: Decimal
    status: str
    provider_reference: Optional[str]
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

# Ledger Schemas
class LedgerResponse(BaseModel):
    id: int
    customer_id: int
    invoice_id: Optional[int]
    entry_type: str
    amount: Decimal
    currency: str
    reference_id: str
    description: Optional[str]
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)