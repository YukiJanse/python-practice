from fastapi import FastAPI
import pandas as pd
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/users")
def get_users():
    return  users

@app.get("/data")
def get_data():
    df = pd.DataFrame({
        "name": ["Yuki", "Anna"],
        "age": [38, 32]
    })
    return df.to_dict(orient="records")

users = []

class User(BaseModel):
    name: str
    age: int

@app.post("/users")
def create_user(user: User):
    users.append(user)
    return {
        "message": "User created",
        "user": user
    }

@app.get("/analysis/{min_score}")
def analyze_data(min_score: int):
    df = pd.read_csv("data.csv")
    filtered = df[df["score"] >= min_score]

    return filtered.to_dict(orient="records")