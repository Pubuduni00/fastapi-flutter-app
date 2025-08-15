from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB connection
client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["test_db"]
collection = db["users"]  


class UserRequest(BaseModel): 
    name: str
    email: str
    age: int

@app.get("/")
async def root():
    return {"message": "API is running"}

@app.post("/add_user")  
async def add_user(data: UserRequest):  
    result = await collection.insert_one({
        "name": data.name,
        "email": data.email,
        "age": data.age
    })
    return {"message": "User data saved successfully", "id": str(result.inserted_id)}

@app.get("/users")  
async def get_users():
    users = await collection.find().to_list(100)  
    for user in users:  
        user["_id"] = str(user["_id"])
    return users