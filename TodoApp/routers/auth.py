from fastapi import APIRouter,Depends,HTTPException
from datetime import timedelta,datetime,timezone
from pydantic import BaseModel
from models import Users
from passlib.context import CryptContext
from database import DbSession
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from typing import Annotated
from jose import jwt,JWTError
from fastapi import status 




router=APIRouter(
    prefix="/auth",
    tags=['auth']
)
SECRET_KEY='a6fdf45f9a26cd8e7a792ec26e80f216abf7dff3043a046e5741eea76675cab5'
ALGORITHM="HS256"
bcrypt_context=CryptContext(schemes=['bcrypt'], deprecated='auto')
oauth2_bearer=OAuth2PasswordBearer(tokenUrl='/auth/token')

class create_user_request(BaseModel):
    username:str
    email:str
    first_name:str 
    last_name:str
    password:str
    role:str
    phone_number:str
    
    
class Token(BaseModel):
    access_token:str
    token_type:str

@router.post("/")
def create_user(db:DbSession,
                create_user_request:create_user_request):
    create_user_model=Users(
        email=create_user_request.email,
        username=create_user_request.username,
        first_name=create_user_request.first_name,
        last_name=create_user_request.last_name,
        role=create_user_request.role,
        hashed_password=bcrypt_context.hash(create_user_request.password),
        is_active=True,
        phone_number=create_user_request.phone_number
        
     ) 
    
    db.add(create_user_model)
    db.commit()
    

def create_access_token(username:str,user_id:int,role:str,expires_delta:timedelta):
    encode={'sub':username,'id':user_id,'role':role}
    expires=datetime.now(timezone.utc)+expires_delta
    encode.update({'exp':expires})
    return jwt.encode(encode,SECRET_KEY,algorithm=ALGORITHM)

def get_current_user(token:Annotated[str,Depends(oauth2_bearer)]):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username:str =payload.get("sub")
        user_id:int =payload.get('id')
        user_role:int =payload.get('role')
        if username is None or user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="could not validate user")
        return {'username':username,'id':user_id,'user_role':user_role}
    except JWTError:
             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="could not validate user")


user_dependency = Annotated[
    dict,
    Depends(get_current_user)
]



def authinticate_user(username:str,password:str,db):
    user=db.query(Users).filter(Users.username==username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password,user.hashed_password):
        return False
    return user
    
@router.post("/token",response_model=Token)
def login_for_access_token(form_data:Annotated[OAuth2PasswordRequestForm,Depends()],
                             db:DbSession):
    user=authinticate_user(form_data.username,form_data.password,db)
    if not user:
         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="could not validate user")
    token=create_access_token(user.username,user.id,user.role,timedelta(minutes=30))
    return {'access_token':token,'token_type':'bearer'}
   
    
    
        
