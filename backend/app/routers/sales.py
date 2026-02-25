from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import schemas, crud
from app.services import sales_analytics

router = APIRouter(
    prefix="/api/v1/sales",
    tags=["Sales"]
)

@router.post("/add", response_model=schemas.SaleResponse)
def add_sale(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    return crud.create_sale(db, sale)


@router.get("/all", response_model=list[schemas.SaleResponse])
def read_sales(db: Session = Depends(get_db)):
    return crud.get_all_sales(db)


@router.get("/summary")
def sales_summary(db: Session = Depends(get_db)):
    return crud.get_sales_summary(db)

@router.get("/monthly-revenue")
def monthly_revenue(db: Session = Depends(get_db)):
    return sales_analytics.get_monthly_revenue(db)


@router.get("/top-products")
def top_products(db: Session = Depends(get_db)):
    return sales_analytics.get_top_products(db)

@router.get("/forecast")
def forecast_sales(db: Session = Depends(get_db)):
    return sales_analytics.forecast_revenue(db)