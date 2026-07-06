from fastapi import FastAPI , status, Response, HTTPException
from fastapi.params import Depends
from sqlalchemy.orm import Session
from .import schemas
from typing import List
from .import models
from .database import engine, SessionLocal
from .database import get_db
from .routers import product, seller, login
app =FastAPI(
    title="Producs API",
    description= "Get details for all the producs on the website",
    terms_of_service= "www.google.com",
    contact={
        "Developer Name": "Anish Pandit",
        "website": "www.google.com",
        "email":"demo@gmail.com",
    },
    license_info=  {
        "name": "Anish",
        "url": "https://www.google.com"
    },
    # docs_url= "/documentations", redoc_url= None
)
app.include_router(product.router)
app.include_router(seller.router)
app.include_router(login.router)

models.Base.metadata.create_all(engine)




    
    
