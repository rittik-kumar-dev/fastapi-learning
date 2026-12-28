from fastapi import FastAPI,Depends,HTTPException

import models

from database import engine
from starlette import status
from routers import auth,todos,admin,user


app = FastAPI()
app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(user.router)


models.Base.metadata.create_all(bind=engine)