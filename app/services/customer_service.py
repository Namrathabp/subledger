from fastapi import HTTPException, status
from app.schemas import CustomerCreate
from app.repositories.customer_repository import CustomerRepository

class CustomerService:
    def __init__(self, customer_repo: CustomerRepository):
        self.customer_repo = customer_repo

    def create_customer(self, data: CustomerCreate):
        existing = self.customer_repo.get_by_email(data.email)
        if existing:
            raise HTTPException(status_code=400, detail="Customer email must be unique.")
        return self.customer_repo.create(**data.model_dump())

    def get_customer(self, customer_id: int):
        customer = self.customer_repo.get_by_id(customer_id)
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found.")
        return customer

    def list_customers(self):
        return self.customer_repo.list_all()