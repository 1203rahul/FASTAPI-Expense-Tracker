from sqlalchemy.orm import Session
import models, schemas

def create_expense(db: Session, expense: schemas.ExpenseCreate):
    obj = models.Expense(**expense.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_expenses(db: Session):
    return db.query(models.Expense).all()

def delete_expense(expense_id: int, db:Session):
    obj = db.query(models.Expense).get(expense_id)
    if obj:
        db.delete(obj)
        db.commit()



