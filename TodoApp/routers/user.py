from fastapi import Depends,HTTPException, APIRouter
from sqlalchemy.orm import Session
import models
from models import Todos,Users
from database import DbSession
from pydantic import BaseModel,Field
from routers.auth import user_dependency
from fastapi import status
from passlib.context import CryptContext




from typing import Annotated
from fastapi import Depends
from routers.auth import bcrypt_context

class ChangePasswordRequest(BaseModel):
    current_password: str =Field(min_length=8)
    new_password: str
class phone_number_change(BaseModel):
    new_phone_number:str



router= APIRouter(prefix='/user',
                  tags=['user'])
@router.get("/me")
def get_user(user:user_dependency,db:DbSession):
    if user is None:
        raise HTTPException(status_code=401,detail="authintication failed")
    
    return db.query(Users).filter(Users.id==user.get("id")).first()


@router.put("/change-password")
def change_password(
    request: ChangePasswordRequest,
    user: user_dependency,
    db: DbSession
):
    db_user=db.query(Users).filter(Users.id==user["id"]).first()
    if db_user is None:
        raise HTTPException(status_code=404,detail='user not found')
    
    check=bcrypt_context.verify(request.current_password,db_user.hashed_password)
    if check is False:
        raise HTTPException(status_code=400,detail="wrong password")
    new_hashed_password = bcrypt_context.hash(
    request.new_password
)
    db_user.hashed_password=new_hashed_password
    db.commit()
    
    
@router.put("/change-phone_number")
def change_phone_number(
    number:phone_number_change,
    user: user_dependency,
    db: DbSession
):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="authintication failed")
    db_user=db.query(Users).filter(Users.id==user.get('id')).first()
    
    if db_user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="authintication failed")
    
    db_user.phone_number=number.new_phone_number
    db.commit()
    
    
    
    
   