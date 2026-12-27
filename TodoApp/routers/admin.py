from fastapi import Depends,HTTPException, APIRouter
from sqlalchemy.orm import Session
import models
from models import Todos
from database import DbSession
from pydantic import BaseModel,Field
from routers.auth import user_dependency
from fastapi import status




from typing import Annotated
from fastapi import Depends



router= APIRouter(prefix='/Admin',
                  tags=['admin'])
@router.get("/todo", status_code=status.HTTP_200_OK)
def read_all (user:user_dependency,db:DbSession):
    if user is None or user.get('user_role')!='admin':
        raise HTTPException(status_code=401,detail='authintication failed')

@router.delete("/todos/{todo_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(user:user_dependency,db:DbSession,todo_id:int):
    if user in None or user.get('user_role')!='admin':
        raise HTTPException(status_code=404,detail='todo not found')
    todo_model=db.query(Todos.id==todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail='todo not found')
    db.query(Todos).filter(Todos.id==todo_id).delete()
    db.commit()
    