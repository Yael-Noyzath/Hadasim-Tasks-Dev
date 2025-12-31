import argparse
import json
import os
from pydantic import BaseModel, ValidationError
from pathlib import Path
import typer


app = typer.Typer()

class Iris(BaseModel):
    sepal_length: float
    sepal_width: float
    species: str

#python task_2.py append     '{\"sepal_length\": 123,\"sepal_width\": 123,\"species\":\"ddddd\"}'
#python task_2.py getlast10  

FILE_PATH = r"C:\Users\yael9\OneDrive\שולחן העבודה\Tasks\exercise-3\Data\iris.json"

def read():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                print("s")
                return []
    else:
        print("else")
    return []

@app.command()
def append(payload: str):
    print(payload)
    try:
        my_data = json.loads(payload)  # payload צריך להיות מחרוזת JSON תקנית
        obj = Iris.model_validate(my_data)  # Pydantic v2
        data = read()
        data.append(obj.dict())
        with open(FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
    except (ValueError, ValidationError):
        print("קלט לא תקין")

@app.command()
def getLast10():
    data = read()
    if not data:
      print("No data")
      return
    else:
        last_10 = data[-10:]
        for d in data[-10:]:
            print(json.dumps(d, indent=2))
            


if __name__ == "__main__":
    app()

