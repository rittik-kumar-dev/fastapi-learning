from fastapi import Depends,HTTPException, APIRouter
from sqlalchemy.orm import Session
import models
from models import Todos
from database import DbSession
from pydantic import BaseModel,Field


router= APIRouter()

class Todo_request(BaseModel):
        
        title :str = Field(min_length=3)
        description :str= Field(min_length=3,max_length=100)
        priority :int=Field(gt=0,lt=6)
        complete : bool
        

@router.get("/")
def get_all(db: DbSession):
    return db.query(models.Todos).all()

@router.get("/todo/{todos_id}")
def read_by_id(todos_id:int, db: DbSession):
    todo_model= db.query(Todos).filter(Todos.id==todos_id).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(status_code=404,detail="not found")

@router.post("/create",status_code=201)
def create(todo_req:Todo_request, db: DbSession):
    todo_model=Todos(**todo_req.model_dump())
    db.add(todo_model)
    db.commit()
    