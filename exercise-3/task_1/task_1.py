from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import json
import os
from pydantic import BaseModel


app = FastAPI()

FILE_PATH = r"C:\Users\yael9\OneDrive\שולחן העבודה\Tasks\exercise-3\Data\iris.json"


class Iris(BaseModel):
    sepal_length: float
    sepal_width: float
    species: str

##קריאה מקובץ
def read():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []

##הוספה לקובץ
def append(payload:dict):
    data = read()
    data.append(payload)

    with open(FILE_PATH, "w") as file:
        json.dump(data, file)##, indent=2)
        
@app.post("/append")
async def append_str(payload:Iris):
    append(payload.dict())
    return JSONResponse(content={"message": "appended successfully"})


@app.get("/last10")
async def getLast10():
    data = read()
    last_10 = data[-10:]
    return JSONResponse(content=last_10)
