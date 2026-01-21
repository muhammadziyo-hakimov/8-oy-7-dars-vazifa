from fastapi import FastAPI, Path, Query, Body, Depends
from pydantic import BaseModel, Field
from typing import Annotated

from database import Base, engine, SessionLocal, get_db, Session
import models
from schemas import PersonModel

app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.post(path="/create-person/")
async def create_person(person: PersonModel):
    with SessionLocal() as s:
        per_db = models.Person()
        per_db.first_name = person.first_name
        per_db.last_name = person.last_name

        s.add(per_db)
        s.commit()
        s.refresh(per_db)
    
    return {
        'person':per_db
    }

@app.get(path='/people')
async def get_all_people(db: Session = Depends(get_db)):
    people =  db.query(models.Person).all()

    return people

@app.put(path='/update-person/{per_id}')
async def update_person(per_id: int, person: PersonModel, db: Session = Depends(get_db)):
    per_db = db.query(models.Person).filter(models.Person.id == per_id).first()
    if per_db is not None:
        per_db.first_name = person.first_name
        per_db.last_name = person.last_name

        db.commit()
        db.refresh(per_db)
        return per_db
    
    return {
            'message':'Person not found'
        }


@app.delete(path='/delete-person/{per_id}')
async def delete_person(per_id: int, db: Session = Depends(get_db)):
    per_db = db.query(models.Person).filter(models.Person.id == per_id).first()
    if per_db is not None:
        db.delete(per_db)
        db.commit()

        return {
            'message':"Deleted Successfully"
        }
    return {
        'message':"Person not found"
    }



