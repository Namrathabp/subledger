# SubLedger - SaaS Billing & Ledger System

SubLedger is a clean, extensible backend foundation for managing subscription billing, invoice processing, payment tracking, and double-entry style audit ledger records.

---

## Architecture & LLD Highlights

SubLedger strictly separates concerns across 4 distinct layers:
* **Routers (`app/routers/`)**: Validate request protocols and delegate business logic to services.
* **Services (`app/services/`)**: Enforce business rules, billing workflows, and ledger entries.
* **Repositories (`app/repositories/`)**: Encapsulate DB operations using the Repository Pattern.
* **Models & Schemas (`app/models.py`, `app/schemas.py`)**: Define SQLAlchemy DB mappings and Pydantic validation rules.

*(For detailed ERD diagrams, service tables, and flow diagrams, inspect [`DESIGN.md`](./DESIGN.md)).*

---

### Guide to Run the Application Locally

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd subledger
   ```
2. **Set up virtual environment & install dependencies**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
3. **Run Unit Tests**
   ```
   pytest tests/
   ```
4. **Launch Application**
   ```
   uvicorn main:app --reload
   ```
Access Swagger API Documentation at: http://127.0.0.1:8000/docs

## API ENPOINTS 

| Module | Method | Endpoint | Description |
| :--- | :--- | :--- | :--- |
| **Plans** | `POST` | `/plans` | Create subscription plan |
| | `GET` | `/plans` | List plans |
| | `PATCH` | `/plans/{plan_id}` | Deactivate/Update plan |
| **Customers** | `POST` | `/customers` | Register new customer |
| | `GET` | `/customers` | List customers |
| | `GET` | `/customers/{id}` | Get customer profile |
| | `GET` | `/customers/{id}/ledger` | View customer ledger audit trail |
| **Subscriptions** | `POST` | `/subscriptions` | Subscribe customer to active plan |
| | `PATCH` | `/subscriptions/{id}/cancel` | Cancel active subscription |
| **Invoices** | `POST` | `/invoices/generate` | Generate invoice for subscription |
| | `GET` | `/invoices/{id}` | Fetch invoice details |
| **Payments** | `POST` | `/payments/record` | Record payment attempt & update invoice balance |

## Key Business Rules Enforced
Plan Pricing: Plan price must be strictly greater than 0 (gt=0).

Customer Uniqueness: Customer email addresses must be unique.

Plan Status Checks: Inactive plans cannot accept new subscriptions.

Duplicate Prevention: A customer cannot hold multiple active subscriptions to the same plan.

Invoice Snapshotting: Invoice amount_due is locked from plan price at creation.

Payment Caps: Successful payments cannot exceed remaining unpaid invoice balance.

Append-Only Ledger: Ledger entries are insert-only audit logs with unique reference IDs.


