from fastapi import APIRouter
from pydantic import BaseModel
from models import Users
router=APIRouter()
class create_user_request(BaseModel):
    username:str
    email:str
    first_name:str 
    last_name:str
    password:str
    role:str

@router.post("/auth/")
def create_user(create_user_request:create_user_request):
    create_user_model=Users(
        email=create_user_request.email,
        username=create_user_request.username,
        first_name=create_user_request.first_name,
        last_name=create_user_request.last_name,
        role=create_user_request.role,
        hashed_password=create_user_request.password,
        is_active=True
        
     ) 
    
    return create_user_model