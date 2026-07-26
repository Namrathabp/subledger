from fastapi import FastAPI
from app.db import Base, engine
from app.routers import plans, customers, subscriptions, invoices, payments

# Initialize database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SubLedger API",
    description="Backend billing & ledger system for SaaS platforms.",
    version="1.0.0"
)

# Register route handlers
app.include_router(plans.router)
app.include_router(customers.router)
app.include_router(subscriptions.router)
app.include_router(invoices.router)
app.include_router(payments.router)

@app.get("/")
def root():
    return {"message": "SubLedger API is running smoothly."}