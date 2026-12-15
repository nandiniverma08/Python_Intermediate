
from fastapi import FastAPI
from pydantic import BaseModel
# consume api 
import requests

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}


# Post 

class User(BaseModel):
    name: str
    age: int
    email:str
    

@app.post("/users")
def create_user(user: User):
    return{
        "message": "User craeted sucessfully",
        "user_ name": user.name,
        "user_age": user.age,
        "user_email": user.email  
    }  
    

# GET 

@app.get("/users/{user_id}")
def get_userId(user_id : int):
        return {
            "message": "user fetched successfuly",
            "user_id" : user_id
        }
        

@app.get("/users")
def getUser_age(age : int):
    return{
        "message": "user fetch successfully",
        "age_filter": age
    }
    
    
    
users = [
    {"name": "A", "age": 20},
    {"name": "B", "age": 25},
    {"name": "C", "age": 30}
]

# query parameter with optional age( none in parametr ) 

@app.get("/users")
def get_users(min_age: int = None):
    if min_age is None:
        return users

    result = []

    for user in users:
        if user["age"] >= min_age:
            result.append(user)

    return result


people = [
    {"id": 1, "name": "A", "age": 20},
    {"id": 2, "name": "B", "age": 25},
    {"id": 3, "name": "C", "age": 30}
]

class updateUser(BaseModel):
    name: str
    age: int

@app.patch("/users/{user_id}")
def update_user(user_id: int, updateUser : updateUser):
    
    for user in people:
        if user["id"] == user_id:
            user["name"] = updateUser.name
            user["age"] = updateUser.age
            
            return{
                "message" : "user updated successfully",
                "people" : user
            }
            

    return{
            "message" : "user not found"
    }
    
    