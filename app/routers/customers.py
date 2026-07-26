from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas import CustomerCreate, CustomerResponse, LedgerResponse
from app.repositories.customer_repository import CustomerRepository
from app.repositories.ledger_repository import LedgerRepository
from app.services.customer_service import CustomerService
from app.services.ledger_service import LedgerService

router = APIRouter(prefix="/customers", tags=["Customers"])

def get_customer_service(db: Session = Depends(get_db)):
    return CustomerService(CustomerRepository(db))

def get_ledger_service(db: Session = Depends(get_db)):
    return LedgerService(LedgerRepository(db))

@router.post("", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(data: CustomerCreate, service: CustomerService = Depends(get_customer_service)):
    return service.create_customer(data)

@router.get("", response_model=list[CustomerResponse])
def list_customers(service: CustomerService = Depends(get_customer_service)):
    return service.list_customers()

@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: int, service: CustomerService = Depends(get_customer_service)):
    return service.get_customer(customer_id)

@router.get("/{customer_id}/ledger", response_model=list[LedgerResponse])
def get_customer_ledger(customer_id: int, service: LedgerService = Depends(get_ledger_service)):
    return service.get_customer_ledger(customer_id)