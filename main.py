from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas
from .database import engine, get_db
models.Base.metadata.create_all(bind=engine)
app = FastAPI()
@app.get("/")
def root():
    return {"msg": "ok"}
@app.post("/students/", response_model=schemas.StudentResponse)
def create(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    db_s = db.query(models.Student).filter(models.Student.email == student.email).first()
    if db_s:
        raise HTTPException(status_code=400, detail="Email exists")
    new = models.Student(**student.dict())
    db.add(new)
    db.commit()
    db.refresh(new)
    return new
@app.get("/students/", response_model=List[schemas.StudentResponse])
def all(db: Session = Depends(get_db)):
    return db.query(models.Student).all()