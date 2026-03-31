from fastapi import FastAPI, HTTPException
import pandas as pd
from pydantic import BaseModel

app = FastAPI()

@app.get("/analysis/{min_score}")
def analyze_data(min_score: int):
    # validate query/path parameter
    if min_score < 0:
        raise HTTPException(status_code=400, detail="Score must be >= 0")

    df = pd.read_csv("data.csv")
    filtered = df[df["score"] >= min_score]

    result = [
        {**user, "passed": user["score"] >= min_score}
        for user in filtered.to_dict(orient="records")
    ]


    # This way to add data can destroy original data
    #result = []

    #for user in filtered.to_dict(orient="records"):
    #    user["passed"] = user["score"] >= min_score
    #    result.append(user)

    return result