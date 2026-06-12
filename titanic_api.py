from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
import json
import sqlite3
from datetime import datetime

app=FastAPI()
model=joblib.load("titanic.pkl")

#create database
conn=sqlite3.connect("titanic.db",check_same_thread=False)
cursor=conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS titanic_prediction (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                input TEXT,
                prediction REAL,
                created_at TEXT)''')
conn.commit()

class Titanic(BaseModel):
    Pclass:int
    Sex:str
    Age:float
    Fare:float
    Embarked:str
                 
@app.get("/")
def home():
    return {"Message":"Welcome to titanic survive model fastapi Render Deployment"}

@app.post("/predict")
def predict(data:Titanic):
    df=pd.DataFrame([data.model_dump()])
    pred=model.predict(df)[0]

    #insert into table
    cursor.execute('''INSERT INTO titanic_prediction (input,prediction,created_at) VALUES (?,?,?)''', (json.dumps(data.model_dump()),
                                                                                                       int(pred),
                                                                                                       datetime.now().isoformat())
                  )
    conn.commit()
    return {"predicted":int(pred)}

@app.get("/logging")
def get_logs():
    cursor.execute("SELECT *FROM titanic_prediction ORDER BY id DESC")
    rows=cursor.fetchall()
    result=[]
    for row in rows:
        result.append({
            "id":row[0],
            "input":json.loads(row[1]),
            "prediction":row[2],
            "created_at":row[3]
        })
    return result


            
    
    