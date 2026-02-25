from pydantic import BaseModel
from datetime import date


# ----- SALES -----

class SaleBase(BaseModel):
    date: date
    product_name: str
    revenue: float
    quantity: int


class SaleCreate(SaleBase):
    pass


class SaleResponse(SaleBase):
    id: int

    class Config:
        from_attributes = True


# ----- EXPENSES -----

class ExpenseBase(BaseModel):
    date: date
    category: str
    amount: float
    description: str | None = None


class ExpenseCreate(ExpenseBase):
    pass


class ExpenseResponse(ExpenseBase):
    id: int

    class Config:
        from_attributes = True