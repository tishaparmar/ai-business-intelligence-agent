from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import schemas, crud

router = APIRouter(
    prefix="/api/v1/expenses",
    tags=["Expenses"]
)

@router.post("/add", response_model=schemas.ExpenseResponse)
def add_expense(expense: schemas.ExpenseCreate, db: Session = Depends(get_db)):
    return crud.create_expense(db, expense)

@router.get("/all", response_model=list[schemas.ExpenseResponse])
def read_expenses(db: Session = Depends(get_db)):
    return crud.get_all_expenses(db)

@router.get("/summary")
def expense_summary(db: Session = Depends(get_db)):
    return crud.get_expense_summary(db)