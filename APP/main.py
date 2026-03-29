from fastapi import FastAPI
from APP import models
from APP.database.database import engine
from APP.routers import owner, customer, customer_bill, employee, attendance, salary, expense, loan, loan_payments, \
    purchase_item, purchase_shop

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(owner.router)
app.include_router(customer.router)
app.include_router(customer_bill.router)
app.include_router(employee.router)
app.include_router(attendance.router)
app.include_router(salary.router)
app.include_router(expense.router)
app.include_router(loan.router)
app.include_router(loan_payments.router)
app.include_router(purchase_item.router)
app.include_router(purchase_shop.router)

@app.get("/")
def root():
    return {"message": "You are welcome"}