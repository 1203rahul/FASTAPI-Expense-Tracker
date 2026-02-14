from pydantic import BaseModel

class ExpenseCreate(BaseModel):
    title: str
    category: str
    amount: float

class ExpenseOut(ExpenseCreate):
    id: int
    class Config:
        from_attributes = True