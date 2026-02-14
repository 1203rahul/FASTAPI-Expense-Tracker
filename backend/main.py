from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from db import Base, engine, sessionlocal
import schemas, models, crud

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/expenses", response_model = schemas.ExpenseOut)
def create(expense:schemas.ExpenseCreate, db: Session = Depends(get_db)):
    return crud.create_expense(db, expense)

@app.get("/expenses", response_model = list[schemas.ExpenseOut])
def read(db: Session = Depends(get_db)):
    return crud.get_expenses(db)

@app.delete("/expenses/{expense_id}")
def delete(expense_id:int, db: Session = Depends(get_db)):
    crud.delete_expense(expense_id, db)
    return {"ok": "True"}


    