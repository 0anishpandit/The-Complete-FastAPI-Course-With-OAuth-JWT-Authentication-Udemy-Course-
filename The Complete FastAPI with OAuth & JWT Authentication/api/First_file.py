# from fastapi import FastAPI    

# app= FastAPI()   ##created an instance


@app.get('/') ## created a decorator for handling request
def index(): ## Function is created
    return "Hello Hellboy !" ## gives the return for the fucntion

@app.get('/property')
def property():
    return "I am a Hellboy's Property!"

@app.get('/movies')
def movies():
    return {'movie list' : {'Movie 1',"Movie 2", 'Movie 3', 'Movie 4'}}

##  number here is the path parameter
@app.get('/rooms/{number}')
def rooms(number):
    return {f"This is the Room {number}"}

##  number here is the path parameter with datatypes
@app.get('/room/{num}')
def room(num: int):
    return {f"This is the Room Number {num}"}
    
    
@app.get('/') ## created a decorator for handling request
def index(): ## Function is created
    return "Hello Hellboy !" ## gives the return for the fucntion

@app.get('/user/admin')
def admin():
    return "This is static admin Page"

@app.get('/user/{username}')
def username(username):
    return {f"This is a dynamic {username} page."}
    

## this is the query parameter passing the single parameter query only example
@app.get('/id')
def id(query):
    return {f"This is a query parameter {query}"}

## this is the query parameter with passing the double arguments example
@app.get('/ids')
def id(query: int =None, second_query: int =None):
    return {f"This is a query parameter {query} and {second_query}."}


## this is the query parameter with the pathparameter  : Eg: http://127.0.0.1:8000/profile/50/comments?commentid=999
@app.get('/profile/{userid}/comments')
def profile(userid:int,commentid: int):
    return {f"Profile page for user id {userid} and comment with {commentid}"}