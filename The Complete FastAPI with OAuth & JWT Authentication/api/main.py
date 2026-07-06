from fastapi import FastAPI, Form
from pydantic import BaseModel,Field, HttpUrl , ConfigDict
from typing import List , Set
from uuid import UUID
from datetime import date, datetime, time, timedelta


class Profile(BaseModel):
    name : str = Field(example="Suzan Subedi")
    email: str
    age: int
    
class Image(BaseModel):
     url: HttpUrl
     name: str
     
class Event(BaseModel):
    event_id: UUID
    start_date: date
    start_time:datetime
    end_time:datetime
    repeat_time:time
    execute_after:timedelta
    
class Product(BaseModel):
    name: str
    price: int =Field(title="Price of the item", description="This is the price of the product." , gt=0)
    discount: int
    discounted_price: float
    tags: set[str] =[]
    image: List[Image]
    
    # Using this technique for providing the metaddata for the api to make it more understanding 
    model_config = ConfigDict(
    json_schema_extra={
        "example": {
            "name": "Phone",
            "price": 100,
            "discount": 0,
            "discounted_price": 0.0, # Handled safely
            "tags": ["Electronics"],
            "image": [               # Fixed spelling matching the model
                {"url": "http://google.com", "name": "phone image"},
                {"url": "http://google.com", "name": "phone image"}
            ]
        }
    }
    )

        
class Offer(BaseModel):
    name: str 
    description: str
    price: float
    products : List[Product]
        
class User(BaseModel):
    name: str 
    email : str
    
    
app= FastAPI()   ##created an instance

@app.post('/login')
def login(username: str = Form(...), password: str = Form(...)):
    return{'Username': username}

@app.post('/addoffer')
def addoffer(offer:Offer):
    return{offer}
 
@app.post('/addevent')
def addevent(detaisl: Event):
    return{detaisl}
   

@app.post("/purchase")
def purchase(user:User, product:Product):
    return {"User": user , "Product":product}

@app.post('/addproduct/{product_id}')
def addproduct(product: Product,product_id : int, category: str):
    product.discounted_price = product.price - (product.price * product.discount)/100
    
    return {"Product":product_id, "product":product, "Category":category}    

@app.get('/admin')
def admin():
    return {'This is admin page'}

@app.post('/adduser')
def adduser(profile: Profile):
    return profile


