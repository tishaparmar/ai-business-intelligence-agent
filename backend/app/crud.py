from sqlalchemy.orm import Session
from app import models, schemas
from sqlalchemy import func


# ---------------- SALES ----------------

def create_sale(db: Session, sale: schemas.SaleCreate):
    db_sale = models.Sale(**sale.dict())
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale


def get_all_sales(db: Session):
    return db.query(models.Sale).all()


def get_sales_summary(db: Session):
    total_revenue = db.query(func.sum(models.Sale.revenue)).scalar() or 0
    total_quantity = db.query(func.sum(models.Sale.quantity)).scalar() or 0

    return {
        "total_revenue": total_revenue,
        "total_quantity": total_quantity
    }


# ---------------- EXPENSES ----------------

def create_expense(db: Session, expense: schemas.ExpenseCreate):
    db_expense = models.Expense(**expense.dict())
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense


def get_all_expenses(db: Session):
    return db.query(models.Expense).all()


def get_expense_summary(db: Session):
    total_expense = db.query(func.sum(models.Expense.amount)).scalar() or 0

    return {
        "total_expense": total_expense
    }