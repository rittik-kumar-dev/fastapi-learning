from fastapi import APIRouter,Depends
from pydantic import BaseModel
from models import Users
from passlib.context import CryptContext
from database import DbSession
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated




router=APIRouter()
bcrypt_context=CryptContext(schemes=['bcrypt'], deprecated='auto')


class create_user_request(BaseModel):
    username:str
    email:str
    first_name:str 
    last_name:str
    password:str
    role:str

@router.post("/auth/")
def create_user(db:DbSession,
                create_user_request:create_user_request):
    create_user_model=Users(
        email=create_user_request.email,
        username=create_user_request.username,
        first_name=create_user_request.first_name,
        last_name=create_user_request.last_name,
        role=create_user_request.role,
        hashed_password=bcrypt_context.hash(create_user_request.password),
        is_active=True
        
     ) 
    
    db.add(create_user_model)
    db.commit()

def authinticate_user(username:str,password:str,db):
    user=db.query(Users).filter(Users.username==username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password,user.hashed_password):
        return False
    return True
    
@router.post("/token")
def login_for_access_token(form_data:Annotated[OAuth2PasswordRequestForm,Depends()],
                             db:DbSession):
    user=authinticate_user(form_data.username,form_data.password,db)
    if not user:
        return "Failed authintication"
    return "Successful authintication"
   
    
    
        
